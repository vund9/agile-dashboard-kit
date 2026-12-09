#requires -Version 5.1
<#
.SYNOPSIS
Company Desk: giao diện PowerShell cho snapshot công việc trong workspace.
.EXAMPLE
.\Start-CompanyDesk.ps1
.EXAMPLE
.\Start-CompanyDesk.ps1 -Action Status -Once
.EXAMPLE
.\Start-CompanyDesk.ps1 -Action Demo
.EXAMPLE
.\Start-CompanyDesk.ps1 -Action Doctor
.EXAMPLE
.\Start-CompanyDesk.ps1 -Action Ops -Demo -AsOf 2026-12-08
#>
[CmdletBinding()]
param(
    [ValidateSet('Desk', 'Status', 'Doctor', 'Launcher', 'Demo', 'Ops')]
    [string]$Action = 'Desk',
    [string]$Workspace = $PSScriptRoot,
    [switch]$Once,
    [switch]$Demo,
    [string]$AsOf = '',
    [ValidateRange(1, 1000)][int]$Limit = 100
)

Set-StrictMode -Version 2.0
$ErrorActionPreference = 'Stop'
$script:UseDemo = [bool]$Demo -or ($Action -eq 'Demo')
$script:DeskRoot = $null
$script:Python = $null
$script:Backend = $null
$script:LastBackendExit = 0
$script:LauncherExit = 0

function ConvertTo-SafeText {
    param([AllowNull()][object]$Value, [int]$Limit = 240)
    if ($null -eq $Value) { return '' }
    $text = [string]$Value
    # A task title or warning must never send terminal control sequences.
    $text = [regex]::Replace($text, '[\x00-\x1F\x7F-\x9F]', ' ')
    $text = [regex]::Replace($text, '\s+', ' ').Trim()
    if ($text.Length -gt $Limit) {
        if ($Limit -lt 4) { return $text.Substring(0, $Limit) }
        return $text.Substring(0, $Limit - 3) + '...'
    }
    return $text
}

function Get-Field {
    param([AllowNull()][object]$Object, [string]$Name, [AllowNull()][object]$Fallback = $null)
    if ($null -eq $Object) { return $Fallback }
    $property = $Object.PSObject.Properties[$Name]
    if ($null -eq $property -or $null -eq $property.Value) { return $Fallback }
    return $property.Value
}

function Write-DeskError {
    param([string]$Message, [string]$HelpText)
    [Console]::Error.WriteLine('Company Desk: ' + (ConvertTo-SafeText $Message 500))
    if ($HelpText) { [Console]::Error.WriteLine('Cách xử lý: ' + (ConvertTo-SafeText $HelpText 500)) }
}

function Test-InteractiveDesk {
    if ($Once -or $Action -eq 'Status' -or $Action -eq 'Doctor' -or $Action -eq 'Ops') { return $false }
    if (-not [Environment]::UserInteractive -or $Host.Name -ne 'ConsoleHost') { return $false }
    try {
        return (-not [Console]::IsInputRedirected -and -not [Console]::IsOutputRedirected)
    } catch { return $false }
}

function Get-DeskWidth {
    try { return [Math]::Min(110, [Math]::Max(60, $Host.UI.RawUI.WindowSize.Width - 2)) }
    catch { return 88 }
}

function Get-PythonCommand {
    foreach ($name in @('py', 'python', 'python3')) {
        $command = Get-Command $name -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($null -ne $command) {
            $prefix = @()
            if ($name -eq 'py') { $prefix = @('-3') }
            return [pscustomobject]@{ Command = $command; Prefix = $prefix }
        }
    }
    throw 'Không tìm thấy Python 3 trong phiên PowerShell này.'
}

function Invoke-DeskBackend {
    param([ValidateSet('status', 'doctor', 'ops')][string]$Command)
    $arguments = @($script:Python.Prefix) + @($script:Backend, $Command, '--root', $script:DeskRoot, '--format', 'json')
    if ($script:UseDemo -and $Command -in @('status', 'ops')) { $arguments += '--demo' }
    if ($Command -in @('status', 'ops')) { $arguments += @('--limit', [string]$Limit) }
    if ($Command -eq 'ops' -and -not [string]::IsNullOrWhiteSpace($AsOf)) { $arguments += @('--as-of', $AsOf) }

    $oldOutputEncoding = $OutputEncoding
    $oldConsoleEncoding = $null
    $consoleEncodingChanged = $false
    $oldPreference = $ErrorActionPreference
    $captured = @()
    $nativePreference = Get-Variable PSNativeCommandUseErrorActionPreference -ErrorAction SilentlyContinue
    $oldNativePreference = $null
    if ($null -ne $nativePreference) { $oldNativePreference = $nativePreference.Value }
    try {
        # PS 5.1 decodes native stdout using Console.OutputEncoding.
        # Restore both settings after this one call; never write a profile.
        $utf8 = New-Object System.Text.UTF8Encoding($false)
        $OutputEncoding = $utf8
        try {
            $oldConsoleEncoding = [Console]::OutputEncoding
            [Console]::OutputEncoding = $utf8
            $consoleEncodingChanged = $true
        } catch { }
        if ($null -ne $nativePreference) { $PSNativeCommandUseErrorActionPreference = $false }
        $ErrorActionPreference = 'Continue'
        $global:LASTEXITCODE = 0
        $captured = @(& $script:Python.Command.Name @arguments 2>&1)
        $script:LastBackendExit = $LASTEXITCODE
    } catch {
        $script:LastBackendExit = 1
    } finally {
        $ErrorActionPreference = $oldPreference
        $OutputEncoding = $oldOutputEncoding
        if ($consoleEncodingChanged) { try { [Console]::OutputEncoding = $oldConsoleEncoding } catch { } }
        if ($null -ne $nativePreference) { $PSNativeCommandUseErrorActionPreference = $oldNativePreference }
    }
    $stdout = @($captured | Where-Object { $_ -isnot [System.Management.Automation.ErrorRecord] } | ForEach-Object { [string]$_ }) -join "`n"
    $result = $null
    try { $result = $stdout | ConvertFrom-Json -ErrorAction Stop } catch { }
    if ($script:LastBackendExit -ne 0 -or $null -eq $result) {
        $message = Get-Field $result 'error' 'Không đọc được JSON hợp lệ từ backend Python.'
        $helpText = Get-Field $result 'help' 'Kiểm tra Python 3 bằng py -3 --version (hoặc python --version); kiểm tra tools/desk/company_desk.py còn trong bộ giải nén.'
        Write-DeskError (ConvertTo-SafeText $message 400) (ConvertTo-SafeText $helpText 400)
        return $null
    }
    if ($null -ne (Get-Field $result 'error')) {
        Write-DeskError (ConvertTo-SafeText (Get-Field $result 'error') 400) (ConvertTo-SafeText (Get-Field $result 'help') 400)
        $script:LastBackendExit = 1
        return $null
    }
    if (($Command -eq 'status' -and ($null -eq (Get-Field $result 'source') -or $null -eq (Get-Field $result 'counts'))) -or
        ($Command -eq 'doctor' -and $null -eq $result.PSObject.Properties['checks']) -or
        ($Command -eq 'ops' -and ($null -eq (Get-Field $result 'setup') -or $null -eq (Get-Field $result 'pm_items')))) {
        Write-DeskError 'JSON backend không đúng schema Company Desk.' 'Dùng Start-CompanyDesk.ps1 và tools/desk/company_desk.py từ cùng một bản kit.'
        $script:LastBackendExit = 1
        return $null
    }
    return $result
}

function Write-DeskHeader {
    param([string]$Subtitle)
    $width = Get-DeskWidth
    Write-Host ('=' * $width) -ForegroundColor DarkCyan
    Write-Host '  COMPANY DESK' -ForegroundColor Cyan -NoNewline
    Write-Host ('   ' + $Subtitle) -ForegroundColor Yellow
    Write-Host '  Một cửa vào cho công việc, bối cảnh và launcher' -ForegroundColor Gray
    Write-Host ('=' * $width) -ForegroundColor DarkCyan
}

function Get-SafeCount {
    param([AllowNull()][object]$Counts, [string]$Name)
    $number = [long]0
    $value = Get-Field $Counts $Name 0
    if (-not [long]::TryParse([string]$value, [ref]$number) -or $number -lt 0) { return [long]0 }
    return $number
}

function Show-DeskSnapshot {
    param([object]$Snapshot)
    $mode = 'LIVE / FILE LOCAL'
    if ($script:UseDemo) { $mode = 'DEMO / DỮ LIỆU MẪU' }
    Write-DeskHeader $mode
    $width = Get-DeskWidth
    $source = Get-Field $Snapshot 'source'
    $sourceKind = ConvertTo-SafeText (Get-Field $source 'kind' 'unknown') 40
    $sourceLabel = ConvertTo-SafeText (Get-Field $source 'label' 'Chưa có nhãn nguồn') ($width - 10)
    $cutoff = ConvertTo-SafeText (Get-Field $source 'cutoff' 'Không có cutoff từ nguồn') ($width - 10)
    Write-Host ('  Workspace : ' + (ConvertTo-SafeText $script:DeskRoot ($width - 15))) -ForegroundColor Gray
    Write-Host ('  Nguồn     : ' + $sourceLabel + ' [' + $sourceKind + ']') -ForegroundColor White
    Write-Host ('  Cutoff    : ' + $cutoff) -ForegroundColor Gray
    Write-Host ('  Backend   : ' + (ConvertTo-SafeText (Get-Field $Snapshot 'version' '?') 40)) -ForegroundColor DarkGray
    if ($script:UseDemo) {
        Write-Host '  DEMO tách biệt công việc thật; R chỉ đọc lại dữ liệu mẫu.' -ForegroundColor Yellow
    } else {
        Write-Host '  LIVE đọc file local. RUNNING là trạng thái đã ghi, không phải heartbeat.' -ForegroundColor Yellow
    }

    $counts = Get-Field $Snapshot 'counts'
    $total = Get-SafeCount $counts 'total'
    Write-Host ''
    Write-Host ('  JOBS / TASK FILES  ' + $total + ' tổng — ledger riêng với PM ITEMS') -ForegroundColor Cyan
    $rows = @(
        @('running', 'RUNNING', 'Cyan'), @('review', 'REVIEW', 'Yellow'),
        @('blocked', 'BLOCKED', 'Red'), @('done', 'DONE', 'Green'),
        @('planned', 'PLANNED', 'Gray'), @('failed', 'FAILED', 'Red'),
        @('other', 'OTHER', 'DarkGray')
    )
    foreach ($row in $rows) {
        $count = Get-SafeCount $counts $row[0]
        $filled = 0
        if ($total -gt 0) { $filled = [int][Math]::Round([Math]::Min(1.0, [double]$count / [double]$total) * 18) }
        $bar = ('#' * $filled) + ('.' * (18 - $filled))
        Write-Host ('  {0,-9} {1,5}  [{2}]' -f $row[1], $count, $bar) -ForegroundColor $row[2]
    }
    Write-Host '  Thanh biểu diễn số task theo trạng thái; không phải % tiến độ hay quota.' -ForegroundColor DarkGray

    $tasks = @(Get-Field $Snapshot 'tasks' @())
    if ($tasks.Count -eq 1 -and $null -eq $tasks[0]) { $tasks = @() }
    $visible = @($tasks | Select-Object -First 15)
    Write-Host ''
    Write-Host ('  SNAPSHOT TASK / JOB  ' + $visible.Count + ' hiển thị / ' + $total + ' tổng') -ForegroundColor Cyan
    if ($visible.Count -eq 0) {
        Write-Host '  Không có task trong nguồn đang chọn.' -ForegroundColor Gray
    } else {
        $titleWidth = [Math]::Max(14, $width - 32)
        Write-Host ('  {0,-14} {1,-10} {2}' -f 'ID', 'STATE', 'TITLE') -ForegroundColor DarkGray
        foreach ($task in $visible) {
            $id = ConvertTo-SafeText (Get-Field $task 'id' '?') 14
            $state = ConvertTo-SafeText (Get-Field $task 'state' '?') 10
            $title = ConvertTo-SafeText (Get-Field $task 'title' '(không có tiêu đề)') $titleWidth
            Write-Host ('  {0,-14} {1,-10} {2}' -f $id, $state, $title) -ForegroundColor White
            if ($state.ToUpperInvariant() -in @('BLOCKED', 'REVIEW')) {
                $owner = ConvertTo-SafeText (Get-Field $task 'owner' '') ($width - 14)
                $detail = ConvertTo-SafeText (Get-Field $task 'detail' '') ($width - 14)
                if ([string]::IsNullOrWhiteSpace($detail)) {
                    $detail = ConvertTo-SafeText (Get-Field $task 'blocker' '') ($width - 14)
                }
                if (-not [string]::IsNullOrWhiteSpace($owner)) {
                    Write-Host ('    Owner  : ' + $owner) -ForegroundColor Gray
                }
                if (-not [string]::IsNullOrWhiteSpace($detail)) {
                    $detailLabel = 'Detail '
                    if ($state.ToUpperInvariant() -eq 'BLOCKED') { $detailLabel = 'Blocker' }
                    Write-Host ('    ' + $detailLabel + ': ' + $detail) -ForegroundColor Yellow
                }
            }
        }
    }
    if ($tasks.Count -gt 15) { Write-Host '  Bảng giới hạn 15 dòng; xem CLI status trong COMPANY-DESK.txt để đọc đủ.' -ForegroundColor DarkGray }
    if ($sourceKind -eq 'monitor') {
        Write-Host '  [T] mở task files; job Monitor có thể chưa có file Markdown tương ứng.' -ForegroundColor DarkGray
    }

    $warnings = @(Get-Field $Snapshot 'warnings' @())
    if ($warnings.Count -gt 0) {
        Write-Host ''
        Write-Host '  CẦN CHÚ Ý' -ForegroundColor Yellow
        foreach ($warning in $warnings) { Write-Host ('  ! ' + (ConvertTo-SafeText $warning ($width - 6))) -ForegroundColor Yellow }
    }
    $operations = Get-Field $Snapshot 'operations'
    if ($null -ne $operations) { Show-OpsSummary $operations }
    $capabilities = Get-Field $Snapshot 'capabilities'
    Write-Host ''
    Write-Host ('  Launcher capability: ' + (ConvertTo-SafeText (Get-Field $capabilities 'launcher' 'unverified') 100)) -ForegroundColor Gray
    Write-Host '  Không suy ra quyền công cụ, model hay quota từ tên launcher.' -ForegroundColor DarkGray
}

function Show-OpsSummary {
    param([object]$Report)
    $setup = Get-Field $Report 'setup'
    $setupCounts = Get-Field $setup 'counts'
    $pm = Get-Field $Report 'pm_items'
    $counts = Get-Field $pm 'counts'
    $source = Get-Field $pm 'source'
    Write-Host ''
    Write-Host ('  SETUP  ' + (Get-SafeCount $setupCounts 'verified') + '/' + (Get-SafeCount $setupCounts 'total') + ' đã xác minh theo biên bản') -ForegroundColor Cyan
    Write-Host ('  Bắt buộc: ' + (Get-SafeCount $setupCounts 'required_verified') + '/' + (Get-SafeCount $setupCounts 'required_total') + '; chưa tự probe Gems/M365. File có sẵn không phải đã cài.') -ForegroundColor Yellow
    if (-not (Get-Field $setup 'available' $false)) { Write-Host ('  ' + (ConvertTo-SafeText (Get-Field $setup 'label') 170)) -ForegroundColor Yellow }
    $prefix = 'PM ITEMS'
    if (Get-Field $pm 'demo' $false) { $prefix = 'PM ITEMS [DEMO]' }
    Write-Host ('  ' + $prefix + ': ' + (Get-SafeCount $counts 'total') + ' tổng; WIP ' + (Get-SafeCount $counts 'wip') + '; quá hạn ' + (Get-SafeCount $counts 'overdue') + '; blocked ' + (Get-SafeCount $counts 'blocked') + '; chờ ' + (Get-SafeCount $counts 'waiting')) -ForegroundColor Cyan
    Write-Host ('  Nguồn PM: ' + (ConvertTo-SafeText (Get-Field $source 'label') 160)) -ForegroundColor Gray
    Write-Host ('  Cutoff PM: ' + (ConvertTo-SafeText (Get-Field $source 'cutoff' 'Chưa có updated_at')) + ' — MAX(updated_at) khai báo; chưa xác nhận cloud freshness.') -ForegroundColor Gray
}

function Show-DeskOps {
    param([object]$Report)
    $pm = Get-Field $Report 'pm_items'
    $subtitle = 'OPS / SNAPSHOT LOCAL CHỈ ĐỌC'
    if (Get-Field $pm 'demo' $false) { $subtitle = 'OPS / DEMO — DỮ LIỆU GIẢ LẬP' }
    Write-DeskHeader $subtitle
    Show-OpsSummary $Report
    Write-Host ('  As-of: ' + (ConvertTo-SafeText (Get-Field $pm 'as_of') 30) + ' UTC+7; không tạo lịch nhắc hoặc đọc tài khoản.') -ForegroundColor Gray
    $counts = Get-Field $pm 'counts'
    Write-Host ('  Hạn hôm nay: ' + (Get-SafeCount $counts 'open_due_today') + '; 7 ngày tới (không gồm hôm nay): ' + (Get-SafeCount $counts 'next_7_calendar_days') + '; thiếu owner: ' + (Get-SafeCount $counts 'missing_owner') + '; thiếu hạn: ' + (Get-SafeCount $counts 'missing_due')) -ForegroundColor Yellow
    $exceptions = @(Get-Field $pm 'exceptions' @())
    if ($exceptions.Count -eq 1 -and $null -eq $exceptions[0]) { $exceptions = @() }
    $visible = @($exceptions | Select-Object -First 15)
    Write-Host ''
    Write-Host ('  HÀNG ĐỢI NGOẠI LỆ: ' + $visible.Count + ' hiển thị / ' + (Get-Field $pm 'exceptions_total' 0) + ' tổng; số đếm luôn tính toàn bộ nguồn.') -ForegroundColor Cyan
    if ($visible.Count -eq 0) { Write-Host '  Không có ngoại lệ trong nguồn đang chọn; xem nhãn nguồn để phân biệt chưa có dữ liệu.' -ForegroundColor Gray }
    foreach ($item in $visible) {
        Write-Host ('  [' + (ConvertTo-SafeText (Get-Field $item 'id') 16) + '] ' + (ConvertTo-SafeText (Get-Field $item 'title') 72)) -ForegroundColor White
        Write-Host ('    Owner: ' + (ConvertTo-SafeText (Get-Field $item 'owner' '(thiếu)') 40) + '; Due: ' + (ConvertTo-SafeText (Get-Field $item 'due_date' '(thiếu)') 20)) -ForegroundColor Gray
        Write-Host ('    ' + (ConvertTo-SafeText (Get-Field $item 'reason') 160)) -ForegroundColor Yellow
    }
    $effort = Get-Field $pm 'effort'
    foreach ($name in @('estimate_h', 'actual_h')) {
        $coverage = Get-Field $effort $name
        Write-Host ('  ' + $name + ': tổng ' + (Get-Field $coverage 'sum' 0) + ' h; đã ghi ' + (Get-Field $coverage 'reported' 0) + '/' + (Get-Field $coverage 'total' 0) + '; thiếu ' + (Get-Field $coverage 'missing' 0)) -ForegroundColor Gray
    }
    Write-Host '  Giờ chỉ là tổng đã ghi; DONE không phải % tiến độ và không có forecast effort/ETA.' -ForegroundColor DarkGray
    Write-Host '  JSON/TOON đầy đủ: company_desk.py ops --root <workspace> --format json --limit 1000' -ForegroundColor DarkGray
}

function Show-DeskDoctor {
    param([object]$Report)
    Write-DeskHeader 'DOCTOR / KIỂM TRA CHỈ ĐỌC'
    Write-Host ('  Workspace: ' + (ConvertTo-SafeText $script:DeskRoot 160)) -ForegroundColor Gray
    Write-Host ('  Python: ' + (ConvertTo-SafeText $script:Python.Command.Name 60) + ' ' + ($script:Python.Prefix -join ' ')) -ForegroundColor Gray
    $checks = @(Get-Field $Report 'checks' @())
    foreach ($check in $checks) {
        $state = ConvertTo-SafeText (Get-Field $check 'state' '?') 18
        $name = ConvertTo-SafeText (Get-Field $check 'name' '?') 40
        $detail = ConvertTo-SafeText (Get-Field $check 'detail' '') 200
        $color = 'Gray'
        if ($state -match '^(ok|pass|ready|available)$') { $color = 'Green' }
        if ($state -match '(missing|fail|error|blocked)') { $color = 'Yellow' }
        Write-Host ('  [{0}] {1}: {2}' -f $state, $name, $detail) -ForegroundColor $color
    }
    Write-Host ('  Cần chú ý: ' + (Get-Field $Report 'needs_attention' 0)) -ForegroundColor Yellow
    $launcher = Get-Command 'claude-launcher' -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($null -eq $launcher) {
        Write-Host '  claude-launcher: chưa tìm thấy trong phiên PowerShell này.' -ForegroundColor Yellow
    } else {
        Write-Host ('  claude-launcher: tìm thấy (' + $launcher.CommandType + '); chưa xác minh quyền/runtime.') -ForegroundColor Gray
    }
    $capabilities = Get-Field $Report 'capabilities'
    Write-Host ('  Launcher capability từ backend: ' + (ConvertTo-SafeText (Get-Field $capabilities 'launcher' 'unverified') 100)) -ForegroundColor Gray
    Write-Host '  Doctor không cài đặt hay sửa PATH, profile, policy hoặc mạng.' -ForegroundColor DarkGray
}

function Resolve-DeskItem {
    param([string]$RelativePath)
    if ([IO.Path]::IsPathRooted($RelativePath)) { throw 'Chỉ mở đường dẫn tương đối trong workspace.' }
    $target = [IO.Path]::GetFullPath((Join-Path $script:DeskRoot $RelativePath))
    $prefix = $script:DeskRoot.TrimEnd([IO.Path]::DirectorySeparatorChar, [IO.Path]::AltDirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
    if (-not $target.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Đường dẫn nằm ngoài workspace.' }
    $null = Get-Item -LiteralPath $target -Force -ErrorAction Stop
    # Refuse junctions/symlinks in the opened path instead of following one
    # beyond the workspace boundary. The workspace itself is user selected.
    $probePath = $target
    while ($probePath.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase)) {
        $probe = Get-Item -LiteralPath $probePath -Force -ErrorAction Stop
        if (($probe.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) { throw 'Đường dẫn chứa symlink/junction; mở trực tiếp thư mục đích được cho phép.' }
        $probePath = [IO.Path]::GetDirectoryName($probePath.TrimEnd('\', '/'))
        if ([string]::IsNullOrEmpty($probePath)) { break }
    }
    return $target
}

function Open-DeskItem {
    param([string]$RelativePath)
    $target = Resolve-DeskItem $RelativePath
    Invoke-Item -LiteralPath $target -ErrorAction Stop
}

function Open-DeskSkill {
    foreach ($relative in @('.claude/skills/company-orchestrator/SKILL.md', '.github/skills/company-orchestrator/SKILL.md', 'skills/company-orchestrator/SKILL.md', 'skills/company-agent-orchestrator/SKILL.md', 'skills/company-desk/SKILL.md', 'SKILL.md')) {
        if (Test-Path -LiteralPath (Join-Path $script:DeskRoot $relative) -PathType Leaf) {
            Open-DeskItem $relative
            return
        }
    }
    $skillsRoot = Join-Path $script:DeskRoot 'skills'
    if (Test-Path -LiteralPath $skillsRoot -PathType Container) {
        $skills = @(Get-ChildItem -LiteralPath $skillsRoot -Filter 'SKILL.md' -File -Recurse -ErrorAction Stop)
        if ($skills.Count -eq 1) {
            $relative = $skills[0].FullName.Substring($script:DeskRoot.TrimEnd('\', '/').Length + 1)
            Open-DeskItem $relative
            return
        }
        if ($skills.Count -gt 1) { Open-DeskItem 'skills'; return }
    }
    throw 'Chưa tìm thấy Skill của kit tại .claude/skills/company-orchestrator/SKILL.md hoặc thư mục skills.'
}

function Invoke-DeskLauncher {
    $script:LauncherExit = 0
    $launcher = Get-Command 'claude-launcher' -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($null -eq $launcher) {
        Write-DeskError 'Chưa tìm thấy claude-launcher trong phiên PowerShell này.' 'Mở PowerShell công ty nơi launcher đã được IT cấu hình; không cần cài hay sửa profile bằng Company Desk.'
        $script:LauncherExit = 1
        return
    }
    $previousLocation = Get-Location
    try {
        Set-Location -LiteralPath $script:DeskRoot
        Write-Host 'Mở claude-launcher tại workspace. Thoát launcher để quay lại Desk.' -ForegroundColor Cyan
        $global:LASTEXITCODE = 0
        & $launcher.Name
        if ($LASTEXITCODE -ne 0) {
            Write-DeskError ('Launcher trả exit code ' + $LASTEXITCODE + '.') 'Đọc thông báo trực tiếp của launcher; Company Desk chưa xác minh quyền hay quota.'
            $script:LauncherExit = 1
            return
        }
    } catch {
        Write-DeskError 'Không chạy được claude-launcher.' 'Thử lệnh claude-launcher trực tiếp trong PowerShell công ty và kiểm tra cùng IT nếu bị chặn.'
        $script:LauncherExit = 1
    } finally {
        Set-Location -LiteralPath $previousLocation.Path
    }
}

try {
    if ([string]::IsNullOrWhiteSpace($Workspace)) { throw 'Workspace trống.' }
    $resolved = Get-Item -LiteralPath $Workspace -Force -ErrorAction Stop
    if (-not $resolved.PSIsContainer -or $resolved.PSProvider.Name -ne 'FileSystem') { throw 'Workspace phải là thư mục trên filesystem.' }
    $script:DeskRoot = $resolved.FullName
} catch {
    Write-DeskError 'Workspace không hợp lệ hoặc không đọc được.' 'Giải nén trọn bộ, hoặc truyền -Workspace "C:\duong-dan\workspace".'
    exit 2
}

if (-not [string]::IsNullOrWhiteSpace($AsOf)) {
    if ($Action -notin @('Desk', 'Ops')) {
        Write-DeskError '-AsOf chỉ dùng với -Action Ops hoặc menu O của Desk.' 'Dùng -Action Ops -AsOf YYYY-MM-DD để chọn ngày snapshot PM.'
        exit 2
    }
    $parsedAsOf = [datetime]::MinValue
    if (-not [datetime]::TryParseExact($AsOf, 'yyyy-MM-dd', [Globalization.CultureInfo]::InvariantCulture, [Globalization.DateTimeStyles]::None, [ref]$parsedAsOf)) {
        Write-DeskError '-AsOf phải là ngày hợp lệ YYYY-MM-DD.' 'Ví dụ: -Action Ops -AsOf 2026-12-08'
        exit 2
    }
}

if ($Action -eq 'Launcher') { Invoke-DeskLauncher; exit $script:LauncherExit }

try {
    $script:Backend = Resolve-DeskItem 'tools/desk/company_desk.py'
    $script:Python = Get-PythonCommand
} catch {
    Write-DeskError (ConvertTo-SafeText $_.Exception.Message 300) 'Giải nén trọn bộ Company Desk và dùng Python 3 đã được công ty cho phép; không cài tự động.'
    exit 1
}

if ($Action -eq 'Doctor') {
    $report = Invoke-DeskBackend 'doctor'
    if ($null -eq $report) { exit 1 }
    Show-DeskDoctor $report
    exit 0
}

if ($Action -eq 'Ops') {
    $report = Invoke-DeskBackend 'ops'
    if ($null -eq $report) { exit 1 }
    Show-DeskOps $report
    exit 0
}

$interactive = Test-InteractiveDesk
do {
    $snapshot = Invoke-DeskBackend 'status'
    if ($null -eq $snapshot) { exit 1 }
    if ($interactive) { Clear-Host }
    Show-DeskSnapshot $snapshot
    if (-not $interactive) { break }
    Write-Host ''
    Write-Host '  [R] Refresh  [L] Launcher  [T] Task files  [B] Brief  [S] Skill' -ForegroundColor Cyan
    Write-Host '  [O] PM Ops  [D] Demo / live          [Q] Quit' -ForegroundColor Yellow
    try { $choice = (Read-Host '  Chọn').Trim().ToUpperInvariant() } catch { break }
    switch ($choice) {
        'Q' { exit 0 }
        'R' { }
        '' { }
        'O' { $report = Invoke-DeskBackend 'ops'; if ($null -ne $report) { Show-DeskOps $report }; $null = Read-Host 'Nhấn Enter để về Desk' }
        'D' { $script:UseDemo = -not $script:UseDemo }
        'L' { Invoke-DeskLauncher; $null = Read-Host 'Nhấn Enter để về Desk' }
        'T' { try { Open-DeskItem 'tasks' } catch { Write-DeskError $_.Exception.Message 'Kiểm tra thư mục tasks trong workspace.'; $null = Read-Host 'Nhấn Enter để về Desk' } }
        'B' { try { Open-DeskItem 'context/BRIEF.md' } catch { Write-DeskError $_.Exception.Message 'Kiểm tra context/BRIEF.md trong workspace.'; $null = Read-Host 'Nhấn Enter để về Desk' } }
        'S' { try { Open-DeskSkill } catch { Write-DeskError $_.Exception.Message 'Kiểm tra .claude/skills/company-orchestrator/SKILL.md trong workspace.'; $null = Read-Host 'Nhấn Enter để về Desk' } }
        default { Write-Host 'Chọn R, L, T, B, S, O, D hoặc Q.' -ForegroundColor Yellow; $null = Read-Host 'Nhấn Enter để về Desk' }
    }
} while ($interactive)
exit 0
