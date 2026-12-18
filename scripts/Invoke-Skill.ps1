<#
.SYNOPSIS
PowerShell runner for standalone skill repository str-vendor-saas-spend-negotiation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/str-vendor-saas-spend-negotiation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '391'
$SkillSlug = 'str-vendor-saas-spend-negotiation'
$RepoUrl = 'https://github.com/vbc-official/str-vendor-saas-spend-negotiation.git'

$RequiredInputs = @(
    @{ Field = 'Credit Card & AP Ledger'; Detail = 'Trailing 12 months of all software, cloud, and recurring vendor charges.' },
    @{ Field = 'Contract & Renewal Dates'; Detail = 'MSA/Order Form end dates, auto-renewal notice periods (30/60/90 days), and uplift caps.' },
    @{ Field = 'Seat Utilization Logs'; Detail = 'SSO/Okta or admin console last-login data showing active vs dormant seats.' },
    @{ Field = 'Alternative Quotes'; Detail = 'Benchmark pricing or competing vendor quotes for top 10 spend items.' }
)
$Checklist = @(
    'Master SaaS & Vendor Spend Inventory ranked by annual cost',
    'Seat utilization and tool consolidation savings worksheet',
    'Renewal calendar with 60/90-day opt-out alert dates',
    'Vendor negotiation playbook and realized savings tracker'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Auditing Software Subscriptions and Negotiating Vendor Renewals'
            Category = 'Startup, SaaS & Business Finance'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
