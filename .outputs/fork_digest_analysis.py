#!/usr/bin/env python3 -I
"""Fork skill digest analysis — fetches aeon.yml from all active forks and computes divergence."""
import subprocess
import json
import base64
import re
from collections import defaultdict, Counter

FORKS = [
  "Augustas11/aeon", "ufodollar/aeon-ufodollar", "nookeshkarri7/aeon", "rosegoldcruz/aeonSHIT",
  "aminjame7/aeon", "Specstreamai/aeon", "eternaut1/aeon", "developersystens-bot/aeon",
  "imtylervo/aeon", "Skalda555/aeon", "ukiyo-p/aeon", "CamillaTeston/aeon",
  "Nickforall/aeon", "Bastiansure/aeon-bastiansure", "itsablabla/aeon", "aeonone/aeon-aeonone",
  "susilo77/aeon-susilo77", "opencolin/aeon", "domosta/aeon", "SuperFluouss/aeon-superfluouss",
  "chandras19349/aeon", "mohammadi0011/aeon", "Metroxe/aeon", "hypurr-inc/aeon",
  "wtfsayo/aeon", "yusasecurity/aeon", "SorenMoussavian/SorenOS-Aeon", "caigen18/aeon",
  "ardy03851-bit/aeon", "duan521127/aeon", "shubu258/aeon", "njfyanf9-a11y/aeon-njfyanf9-a11y",
  "vaubandev/aeon", "TReinaCOM/aeon", "airdropia/aeon", "o8613844-cpu/aeon-o8613844-cpu",
  "icepy/aeon-token", "moosebizlab/aeon", "xiaozz8/aeon", "00288/aeon",
  "mervwtf/aeon-mervwtf", "sentinelhood/aeon", "FggDarkOnee420/Fgg-aeon", "nhutminh159/aeon-nhutminh159",
  "rauhaton/aeon-rauhaton", "unifirer/aeon", "stevenclaus00/aeon-AIGUY", "Svector-anu/aeon",
  "normancomics/aeon", "Domimueller85/aeon", "Kodawari10/aeon",
  "alexverify/aeon", "enuno/noesis-aeon", "NurstarK/aeon-upstream",
  "beijiangqukuailian/aeon", "swarm-ai-research/aeon-atlas",
  "lawbworld-tech/aeon", "danbuildss/aeon", "youpsla/aeon", "damo-nu11/aeon-minebean",
  "madebyshun/blueagent-aeon", "traewang/aeon-contrib", "Boodszw/Boodszw_Bread",
  "ether-btc/aeon"
]

def gh_api(path):
    result = subprocess.run(
        ["gh", "api", path],
        capture_output=True, text=True, timeout=30
    )
    if result.returncode != 0:
        return None, result.stderr
    try:
        return json.loads(result.stdout), None
    except:
        return None, "json_parse_error"

def parse_aeon_yml_simple(content):
    """Parse aeon.yml skill entries using regex (avoid yaml import issues)."""
    skills = {}
    # Match lines like: skill-name: { enabled: true/false, schedule: "...", model: "...", var: "..." }
    pattern = re.compile(
        r'^\s{2}([\w-]+):\s*\{([^}]+)\}',
        re.MULTILINE
    )
    for m in pattern.finditer(content):
        skill = m.group(1)
        body = m.group(2)

        entry = {}

        en_m = re.search(r'enabled:\s*(true|false)', body)
        if en_m:
            entry['enabled'] = en_m.group(1) == 'true'

        sched_m = re.search(r'schedule:\s*"([^"]*)"', body)
        if sched_m:
            entry['schedule'] = sched_m.group(1)

        model_m = re.search(r'model:\s*"([^"]*)"', body)
        if model_m:
            entry['model'] = model_m.group(1)

        var_m = re.search(r'var:\s*"([^"]*)"', body)
        if var_m:
            entry['var'] = var_m.group(1)

        skills[skill] = entry
    return skills

def fetch_fork_yml(fork):
    data, err = gh_api(f"repos/{fork}/contents/aeon.yml")
    if data is None:
        return None, f"api_error: {err}"

    content_b64 = data.get('content', '')
    if not content_b64:
        return None, "no_content"

    try:
        content = base64.b64decode(content_b64.replace('\n', '')).decode('utf-8')
        return content, None
    except Exception as e:
        return None, f"decode_error: {e}"

# Upstream defaults from aeon.yml (pre-parsed)
UPSTREAM_DEFAULTS = {
    "morning-brief": {"enabled": False, "schedule": "0 7 * * *", "model": None, "var": ""},
    "daily-routine": {"enabled": False, "schedule": "0 7 * * *", "model": None, "var": ""},
    "rss-digest": {"enabled": False, "schedule": "0 7 * * *", "model": None, "var": ""},
    "hacker-news-digest": {"enabled": False, "schedule": "0 7 * * *", "model": None, "var": ""},
    "paper-digest": {"enabled": False, "schedule": "0 7 * * *", "model": None, "var": ""},
    "reddit-digest": {"enabled": False, "schedule": "0 7 * * *", "model": None, "var": ""},
    "telegram-digest": {"enabled": False, "schedule": "30 7 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "issue-triage": {"enabled": False, "schedule": "0 9 * * *", "model": None, "var": ""},
    "pr-triage": {"enabled": False, "schedule": "30 9 * * *", "model": None, "var": ""},
    "pr-skill-triage": {"enabled": False, "schedule": "workflow_dispatch", "model": "claude-sonnet-4-6", "var": ""},
    "pr-review": {"enabled": False, "schedule": "0 9 * * *", "model": None, "var": ""},
    "auto-merge": {"enabled": False, "schedule": "0 14 * * *", "model": None, "var": ""},
    "pr-merge-queue": {"enabled": False, "schedule": "20 14 * * *", "model": None, "var": ""},
    "github-monitor": {"enabled": False, "schedule": "0 9 * * *", "model": None, "var": ""},
    "github-issues": {"enabled": False, "schedule": "0 9 * * *", "model": None, "var": ""},
    "github-trending": {"enabled": False, "schedule": "0 9 * * *", "model": None, "var": ""},
    "github-releases": {"enabled": False, "schedule": "30 9 * * *", "model": None, "var": ""},
    "huggingface-trending": {"enabled": False, "schedule": "30 9 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "token-alert": {"enabled": False, "schedule": "0 12 * * *", "model": None, "var": ""},
    "token-movers": {"enabled": False, "schedule": "0 12 * * *", "model": None, "var": ""},
    "on-chain-monitor": {"enabled": False, "schedule": "0 12 * * *", "model": None, "var": ""},
    "defi-monitor": {"enabled": False, "schedule": "0 12 * * *", "model": None, "var": ""},
    "treasury-info": {"enabled": False, "schedule": "0 12 * * *", "model": None, "var": ""},
    "distribute-tokens": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "defi-overview": {"enabled": False, "schedule": "0 12 * * *", "model": None, "var": ""},
    "rug-scan": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "contract-audit": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "wallet-profile": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "deployer-trace": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "tx-explain": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "holder-concentration": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "monitor-polymarket": {"enabled": False, "schedule": "30 12 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "monitor-kalshi": {"enabled": False, "schedule": "0 13 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "monitor-runners": {"enabled": False, "schedule": "0 12 * * *", "model": None, "var": ""},
    "token-pick": {"enabled": False, "schedule": "0 12 * * *", "model": None, "var": ""},
    "token-report": {"enabled": False, "schedule": "30 12 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "price-threshold-alert": {"enabled": False, "schedule": "*/30 * * * *", "model": "claude-sonnet-4-6", "var": ""},
    "market-context-refresh": {"enabled": False, "schedule": "0 13 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "narrative-tracker": {"enabled": False, "schedule": "30 13 * * *", "model": None, "var": ""},
    "polymarket-comments": {"enabled": False, "schedule": "0 13 * * *", "model": None, "var": ""},
    "unlock-monitor": {"enabled": False, "schedule": "0 10 * * 1", "model": None, "var": ""},
    "aixbt-pulse": {"enabled": False, "schedule": "0 9,21 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "article": {"enabled": False, "schedule": "0 14 * * *", "model": None, "var": ""},
    "technical-explainer": {"enabled": False, "schedule": "30 14 * * *", "model": None, "var": ""},
    "digest": {"enabled": False, "schedule": "0 14 * * *", "model": None, "var": ""},
    "research-brief": {"enabled": False, "schedule": "0 14 * * *", "model": None, "var": ""},
    "deep-research": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "last30": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "paper-pick": {"enabled": False, "schedule": "0 14 * * *", "model": None, "var": ""},
    "search-skill": {"enabled": False, "schedule": "0 14 * * *", "model": None, "var": ""},
    "security-digest": {"enabled": False, "schedule": "0 14 * * *", "model": None, "var": ""},
    "idea-capture": {"enabled": False, "schedule": "0 14 * * *", "model": None, "var": ""},
    "deal-flow": {"enabled": False, "schedule": "0 14 * * 1", "model": None, "var": ""},
    "reg-monitor": {"enabled": False, "schedule": "0 14 * * 3", "model": None, "var": ""},
    "push-recap": {"enabled": False, "schedule": "0 15 * * *", "model": None, "var": ""},
    "repo-article": {"enabled": False, "schedule": "0 15 * * *", "model": None, "var": ""},
    "repo-actions": {"enabled": False, "schedule": "0 15 * * *", "model": None, "var": ""},
    "repo-pulse": {"enabled": False, "schedule": "0 15 * * *", "model": None, "var": ""},
    "star-milestone": {"enabled": False, "schedule": "15 15 * * *", "model": None, "var": ""},
    "star-momentum-alert": {"enabled": False, "schedule": "10 10 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "project-lens": {"enabled": False, "schedule": "30 15 * * 1,3,5", "model": None, "var": ""},
    "repo-scanner": {"enabled": False, "schedule": "0 15 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "skill-security-scan": {"enabled": False, "schedule": "0 16 * * 1", "model": None, "var": ""},
    "code-health": {"enabled": False, "schedule": "0 16 * * *", "model": None, "var": ""},
    "changelog": {"enabled": False, "schedule": "0 16 * * *", "model": None, "var": ""},
    "external-feature": {"enabled": False, "schedule": "30 16 * * *", "model": None, "var": ""},
    "vuln-scanner": {"enabled": False, "schedule": "0 16 * * 6", "model": None, "var": ""},
    "deploy-prototype": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "autoresearch": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "create-skill": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "fetch-tweets": {"enabled": False, "schedule": "0 17 * * *", "model": None, "var": ""},
    "refresh-x": {"enabled": False, "schedule": "0 17 * * *", "model": None, "var": ""},
    "list-digest": {"enabled": False, "schedule": "0 17 * * *", "model": None, "var": ""},
    "write-tweet": {"enabled": False, "schedule": "0 17 * * *", "model": None, "var": ""},
    "reply-maker": {"enabled": False, "schedule": "0 17 * * *", "model": None, "var": ""},
    "remix-tweets": {"enabled": False, "schedule": "30 17 * * *", "model": None, "var": ""},
    "tweet-roundup": {"enabled": False, "schedule": "0 17 * * *", "model": None, "var": ""},
    "agent-buzz": {"enabled": False, "schedule": "30 17 * * *", "model": None, "var": ""},
    "farcaster-digest": {"enabled": False, "schedule": "0 17 * * *", "model": None, "var": ""},
    "vibecoding-digest": {"enabled": False, "schedule": "30 17 * * *", "model": None, "var": ""},
    "channel-recap": {"enabled": False, "schedule": "0 17 * * 0", "model": None, "var": ""},
    "rss-feed": {"enabled": False, "schedule": "30 17 * * *", "model": None, "var": ""},
    "thread-formatter": {"enabled": False, "schedule": "30 17 * * *", "model": None, "var": ""},
    "update-gallery": {"enabled": False, "schedule": "0 18 * * 0", "model": None, "var": ""},
    "syndicate-article": {"enabled": False, "schedule": "30 15 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "goal-tracker": {"enabled": False, "schedule": "0 18 * * *", "model": None, "var": ""},
    "skill-health": {"enabled": True, "schedule": "0 18 * * *", "model": None, "var": ""},
    "api-health-probe": {"enabled": True, "schedule": "0 10 * * *", "model": None, "var": ""},
    "skill-analytics": {"enabled": False, "schedule": "30 18 * * 3", "model": "claude-sonnet-4-6", "var": ""},
    "self-improve": {"enabled": False, "schedule": "0 18 1/2 * *", "model": None, "var": ""},
    "reflect": {"enabled": False, "schedule": "0 18 * * *", "model": None, "var": ""},
    "action-converter": {"enabled": False, "schedule": "0 18 * * *", "model": None, "var": ""},
    "startup-idea": {"enabled": False, "schedule": "0 18 * * *", "model": None, "var": ""},
    "tool-builder": {"enabled": False, "schedule": "reactive", "model": None, "var": ""},
    "skill-repair": {"enabled": False, "schedule": "reactive", "model": None, "var": ""},
    "evening-recap": {"enabled": False, "schedule": "0 21 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "vercel-projects": {"enabled": False, "schedule": "0 18 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "cost-report": {"enabled": False, "schedule": "0 7 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "spend-monitor": {"enabled": False, "schedule": "0 12 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "ai-framework-watch": {"enabled": True, "schedule": "30 8 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "competitor-launch-radar": {"enabled": False, "schedule": "0 10 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "ecosystem-pulse": {"enabled": True, "schedule": "0 11 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "sparkleware-catalog": {"enabled": False, "schedule": "0 9 * * 2", "model": "claude-sonnet-4-6", "var": ""},
    "fleet-state": {"enabled": True, "schedule": "0 8 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "fork-fleet": {"enabled": False, "schedule": "0 10 * * 1", "model": None, "var": ""},
    "fork-cohort": {"enabled": True, "schedule": "0 19 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "fork-release-tracker": {"enabled": True, "schedule": "30 19 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "contributor-spotlight": {"enabled": True, "schedule": "0 20 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "fork-first-run-alert": {"enabled": True, "schedule": "30 20 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "skill-evals": {"enabled": True, "schedule": "0 6 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "skill-update-check": {"enabled": True, "schedule": "0 19 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "spawn-instance": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "fleet-control": {"enabled": False, "schedule": "0 9,15 * * *", "model": None, "var": ""},
    "fleet-scorecard": {"enabled": True, "schedule": "0 13 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "weekly-review": {"enabled": False, "schedule": "0 19 * * 1", "model": None, "var": ""},
    "weekly-shiplog": {"enabled": False, "schedule": "0 9 * * 1", "model": None, "var": ""},
    "skill-leaderboard": {"enabled": True, "schedule": "0 17 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "fork-contributor-leaderboard": {"enabled": True, "schedule": "30 17 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "contributor-reward": {"enabled": False, "schedule": "30 9 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "operator-scorecard": {"enabled": True, "schedule": "30 10 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "follow-up-patrol": {"enabled": True, "schedule": "0 11 * * 2", "model": "claude-sonnet-4-6", "var": ""},
    "fork-skill-digest": {"enabled": True, "schedule": "30 18 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "fork-skill-gap": {"enabled": True, "schedule": "0 21 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "fleet-skill-adoption": {"enabled": True, "schedule": "0 22 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "fork-health-score": {"enabled": True, "schedule": "45 10 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "workflow-security-audit": {"enabled": True, "schedule": "0 16 * * 0", "model": None, "var": ""},
    "skill-graph": {"enabled": False, "schedule": "0 17 * * 0", "model": None, "var": ""},
    "atlas": {"enabled": True, "schedule": "0 4 * * 0", "model": None, "var": ""},
    "atlas-layers": {"enabled": True, "schedule": "0 5 * * 0", "model": None, "var": ""},
    "atlas-improve": {"enabled": True, "schedule": "0 6 1 * *", "model": None, "var": ""},
    "skill-freshness": {"enabled": True, "schedule": "0 8 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "smithery-manifest": {"enabled": False, "schedule": "0 6 1/7 * *", "model": "claude-sonnet-4-6", "var": ""},
    "show-hn-draft": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "product-hunt-launch": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "v4-readiness": {"enabled": False, "schedule": "workflow_dispatch", "model": "claude-sonnet-4-6", "var": ""},
    "schedule-ads": {"enabled": False, "schedule": "0 8 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "create-campaign": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "auto-workflow": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "onboard": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "polymarket": {"enabled": False, "schedule": "45 12 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "wallet-digest": {"enabled": False, "schedule": "30 12 * * *", "model": None, "var": ""},
    "pm-pulse": {"enabled": False, "schedule": "0 13 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "pm-intel": {"enabled": False, "schedule": "30 13 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "pm-manipulation": {"enabled": False, "schedule": "15 13 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "rwa-pulse": {"enabled": False, "schedule": "0 12 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "compute-pulse": {"enabled": False, "schedule": "0 11 * * 6", "model": "claude-sonnet-4-6", "var": ""},
    "x402-monitor": {"enabled": False, "schedule": "0 12 * * 2", "model": "claude-sonnet-4-6", "var": ""},
    "mcp-pulse": {"enabled": False, "schedule": "0 10 * * 5", "model": "claude-sonnet-4-6", "var": ""},
    "agent-displacement": {"enabled": False, "schedule": "0 11 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "launch-radar": {"enabled": False, "schedule": "30 10 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "topic-momentum": {"enabled": False, "schedule": "30 6 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "narrative-convergence": {"enabled": False, "schedule": "0 13 * * *", "model": "claude-sonnet-4-6", "var": ""},
    "tweet-digest": {"enabled": False, "schedule": "0 17 * * *", "model": None, "var": ""},
    "builder-map": {"enabled": False, "schedule": "0 10 * * 2", "model": "claude-sonnet-4-6", "var": ""},
    "pr-tracker": {"enabled": False, "schedule": "30 9 * * *", "model": None, "var": ""},
    "repo-revive": {"enabled": False, "schedule": "0 10 * * 6", "model": None, "var": ""},
    "feature": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "disclosure-tracker": {"enabled": False, "schedule": "15 16 * * *", "model": None, "var": ""},
    "vuln-tracker": {"enabled": False, "schedule": "30 16 * * *", "model": None, "var": ""},
    "pvr-watchlist": {"enabled": False, "schedule": "0 16 * * 6", "model": None, "var": ""},
    "pvr-triage-monitor": {"enabled": False, "schedule": "30 16 * * 6", "model": None, "var": ""},
    "engagement-act": {"enabled": False, "schedule": "30 9 * * *", "model": None, "var": ""},
    "idea-pipeline": {"enabled": False, "schedule": "0 18 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "idea-validator": {"enabled": False, "schedule": "30 18 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "milestone-tracker": {"enabled": False, "schedule": "0 19 * * 1", "model": None, "var": ""},
    "note-taking": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "batch-health": {"enabled": False, "schedule": "30 8 * * *", "model": None, "var": ""},
    "run-frequency-guard": {"enabled": False, "schedule": "0 23 * * *", "model": None, "var": ""},
    "config-validator": {"enabled": False, "schedule": "30 16 * * 0", "model": None, "var": ""},
    "janitor": {"enabled": False, "schedule": "30 5 * * 0", "model": None, "var": ""},
    "memory-flush": {"enabled": False, "schedule": "30 21 * * *", "model": None, "var": ""},
    "memory-structural-dedupe": {"enabled": False, "schedule": "10 6 2/2 * *", "model": None, "var": ""},
    "self-review": {"enabled": False, "schedule": "30 19 * * 0", "model": "claude-sonnet-4-6", "var": ""},
    "signal-verdict": {"enabled": False, "schedule": "0 8 * * 1", "model": "claude-sonnet-4-6", "var": ""},
    "skill-enabler": {"enabled": False, "schedule": "workflow_dispatch", "model": None, "var": ""},
    "heartbeat": {"enabled": True, "schedule": "0 8,14,20 * * *", "model": None, "var": ""},
}

UPSTREAM_SKILLS = set(UPSTREAM_DEFAULTS.keys())

# Skills tagged meta/dev (excluded from DEFAULT_FLIP_ENABLE)
META_SKILLS = {
    "skill-health", "api-health-probe", "skill-evals", "skill-update-check",
    "skill-freshness", "skill-analytics", "batch-health", "run-frequency-guard",
    "config-validator", "self-improve", "reflect", "self-review", "skill-repair",
    "autoresearch", "create-skill", "tool-builder", "skill-enabler",
    "atlas", "atlas-layers", "atlas-improve", "heartbeat",
    "fork-skill-digest", "fork-skill-gap", "fleet-skill-adoption", "fork-health-score",
    "fork-cohort", "fork-release-tracker", "fork-fleet", "fork-contributor-leaderboard",
    "fork-first-run-alert", "skill-leaderboard", "fleet-state", "fleet-scorecard",
    "operator-scorecard", "follow-up-patrol", "fleet-control", "workflow-security-audit",
    "memory-flush", "memory-structural-dedupe", "janitor", "signal-verdict",
    "skill-graph", "skill-security-scan", "skill-graph", "cost-report", "spend-monitor",
    "smithery-manifest", "onboard", "spawn-instance",
}

results = {}
n_ok = 0
n_skip = 0

print("Fetching fork aeon.yml files...")
for fork in FORKS:
    content, err = fetch_fork_yml(fork)
    if content:
        skills = parse_aeon_yml_simple(content)
        results[fork] = {"status": "ok", "skills": skills}
        n_ok += 1
        print(f"  OK: {fork} ({len(skills)} skills parsed)")
    else:
        results[fork] = {"status": "skip", "error": err}
        n_skip += 1
        print(f"  SKIP: {fork} — {err}")

print(f"\nFetched: {n_ok} OK, {n_skip} skipped")

# Tier forks
n_configured = 0
n_template = 0
n_unreadable = 0
configured_forks = {}

for fork, data in results.items():
    if data["status"] != "ok":
        n_unreadable += 1
        continue

    fork_skills = data["skills"]
    enabled_diff = 0
    var_overrides = 0
    model_overrides = 0
    schedule_overrides = 0

    for skill, upstream in UPSTREAM_DEFAULTS.items():
        fork_skill = fork_skills.get(skill, {})

        fork_enabled = fork_skill.get("enabled")
        if fork_enabled is not None and fork_enabled != upstream["enabled"]:
            enabled_diff += 1

        fork_var = fork_skill.get("var")
        if fork_var is not None and fork_var != upstream["var"] and fork_var != "":
            var_overrides += 1

        fork_model = fork_skill.get("model")
        if fork_model is not None and fork_model != upstream.get("model"):
            model_overrides += 1

        fork_sched = fork_skill.get("schedule")
        if fork_sched is not None and fork_sched != upstream["schedule"]:
            schedule_overrides += 1

    total_signal = enabled_diff + var_overrides + model_overrides + schedule_overrides

    if total_signal >= 1:
        n_configured += 1
        configured_forks[fork] = {
            "enabled_diff": enabled_diff,
            "var_overrides": var_overrides,
            "model_overrides": model_overrides,
            "schedule_overrides": schedule_overrides,
            "skills": fork_skills,
        }
    else:
        n_template += 1

n_active = len(FORKS)
print(f"\nTiers: {n_configured} configured, {n_template} template, {n_unreadable} unreadable")
print(f"N_CONFIGURED: {n_configured}")

if n_configured < 2:
    print("STATUS: FORK_SKILL_DIGEST_TEMPLATE_FLEET")
    exit(0)

# Aggregate divergence
skill_divergence = {}

for skill in UPSTREAM_SKILLS:
    upstream = UPSTREAM_DEFAULTS[skill]
    up_enabled = upstream["enabled"]

    forks_enabled_count = 0
    forks_disabled_count = 0
    var_values = []
    model_values = []
    schedule_values = []
    var_override_count = 0
    model_override_count = 0
    schedule_override_count = 0

    for fork, data in configured_forks.items():
        fork_skills = data["skills"]
        fork_skill = fork_skills.get(skill, {})

        fork_enabled = fork_skill.get("enabled")
        if fork_enabled is True:
            forks_enabled_count += 1
        elif fork_enabled is False:
            forks_disabled_count += 1

        fork_var = fork_skill.get("var")
        if fork_var is not None and fork_var != upstream["var"] and fork_var != "":
            var_override_count += 1
            var_values.append(fork_var)

        fork_model = fork_skill.get("model")
        if fork_model is not None and fork_model != upstream.get("model"):
            model_override_count += 1
            model_values.append(fork_model)

        fork_sched = fork_skill.get("schedule")
        if fork_sched is not None and fork_sched != upstream["schedule"]:
            schedule_override_count += 1
            schedule_values.append(fork_sched)

    # Divergence pct
    if not up_enabled:
        divergence_pct = forks_enabled_count / n_configured
        direction = "ENABLE_UPWARD"
    else:
        divergence_pct = forks_disabled_count / n_configured
        direction = "DISABLE_DOWNWARD"

    # Top var/model/schedule
    top_var = None
    if var_values:
        c = Counter(var_values)
        top_val, top_count = c.most_common(1)[0]
        if top_count >= 2:
            top_var = {"value": top_val, "count": top_count}

    top_model = None
    if model_values:
        c = Counter(model_values)
        top_val, top_count = c.most_common(1)[0]
        if top_count >= 2:
            top_model = {"value": top_val, "count": top_count}

    top_schedule = None
    if schedule_values:
        c = Counter(schedule_values)
        top_val, top_count = c.most_common(1)[0]
        if top_count >= 2:
            top_schedule = {"value": top_val, "count": top_count}

    total_signal = (forks_enabled_count if not up_enabled else forks_disabled_count) + var_override_count + model_override_count + schedule_override_count

    if total_signal > 0 or divergence_pct > 0:
        skill_divergence[skill] = {
            "direction": direction,
            "up_enabled": up_enabled,
            "forks_enabled_count": forks_enabled_count,
            "forks_disabled_count": forks_disabled_count,
            "divergence_pct": divergence_pct,
            "var_override_count": var_override_count,
            "top_var": top_var,
            "model_override_count": model_override_count,
            "top_model": top_model,
            "schedule_override_count": schedule_override_count,
            "top_schedule": top_schedule,
            "total_signal": total_signal,
        }

# Categorize
import math

DEFAULT_FLIP_ENABLE = []
DEFAULT_FLIP_DISABLE = []
MODEL_CONSENSUS = []
VAR_HOTSPOT = []
EMERGING = []
UNCATEGORIZED = []

DISPATCH_ONLY = {"workflow_dispatch", "reactive"}
DISPATCH_SKILLS = {s for s, d in UPSTREAM_DEFAULTS.items() if d["schedule"] in DISPATCH_ONLY}

for skill, div in sorted(skill_divergence.items(), key=lambda x: -x[1]["divergence_pct"]):
    up = UPSTREAM_DEFAULTS[skill]
    is_meta = skill in META_SKILLS
    is_dispatch = skill in DISPATCH_SKILLS

    categorized = False

    if div["direction"] == "ENABLE_UPWARD" and div["divergence_pct"] >= 0.50 and not is_dispatch and not is_meta:
        DEFAULT_FLIP_ENABLE.append({"skill": skill, "forks": div["forks_enabled_count"], "pct": div["divergence_pct"]})
        categorized = True
    elif div["direction"] == "DISABLE_DOWNWARD" and div["divergence_pct"] >= 0.50 and skill != "heartbeat":
        DEFAULT_FLIP_DISABLE.append({"skill": skill, "forks": div["forks_disabled_count"], "pct": div["divergence_pct"]})
        categorized = True

    if not categorized:
        threshold = max(2, math.ceil(n_configured * 0.40))
        if div["top_model"] and div["model_override_count"] >= threshold:
            MODEL_CONSENSUS.append({"skill": skill, "model": div["top_model"]["value"], "forks": div["model_override_count"]})
            categorized = True

    if not categorized:
        var_threshold = max(2, math.ceil(n_configured * 0.30))
        if div["var_override_count"] >= var_threshold and div["top_var"]:
            VAR_HOTSPOT.append({"skill": skill, "var": div["top_var"]["value"], "forks": div["var_override_count"]})
            categorized = True

    if not categorized:
        if div["direction"] == "ENABLE_UPWARD" and 0.25 <= div["divergence_pct"] < 0.50 and not is_dispatch:
            EMERGING.append({"skill": skill, "pct": div["divergence_pct"], "forks": div["forks_enabled_count"]})
            categorized = True

# Sort results
DEFAULT_FLIP_ENABLE.sort(key=lambda x: -x["pct"])
DEFAULT_FLIP_DISABLE.sort(key=lambda x: -x["pct"])
MODEL_CONSENSUS.sort(key=lambda x: -x["forks"])
VAR_HOTSPOT.sort(key=lambda x: -x["forks"])
EMERGING.sort(key=lambda x: -x["pct"])

print(f"\nBuckets:")
print(f"  DEFAULT_FLIP_ENABLE: {len(DEFAULT_FLIP_ENABLE)}")
for x in DEFAULT_FLIP_ENABLE[:5]:
    print(f"    {x['skill']} — {x['forks']} forks ({x['pct']:.0%})")
print(f"  DEFAULT_FLIP_DISABLE: {len(DEFAULT_FLIP_DISABLE)}")
for x in DEFAULT_FLIP_DISABLE[:5]:
    print(f"    {x['skill']} — {x['forks']} forks ({x['pct']:.0%})")
print(f"  MODEL_CONSENSUS: {len(MODEL_CONSENSUS)}")
for x in MODEL_CONSENSUS[:5]:
    print(f"    {x['skill']} → {x['model']} ({x['forks']} forks)")
print(f"  VAR_HOTSPOT: {len(VAR_HOTSPOT)}")
for x in VAR_HOTSPOT[:5]:
    print(f"    {x['skill']} — {x['forks']} forks set var")
print(f"  EMERGING: {len(EMERGING)}")
for x in EMERGING[:5]:
    print(f"    {x['skill']} — {x['forks']} forks ({x['pct']:.0%})")

# Fork fingerprints
fingerprints = []
for fork, data in configured_forks.items():
    fd = data
    total_overrides = fd["enabled_diff"] + fd["var_overrides"] + fd["model_overrides"] + fd["schedule_overrides"]
    fingerprints.append({
        "fork": fork,
        "total_overrides": total_overrides,
        "enabled_diff": fd["enabled_diff"],
        "var_overrides": fd["var_overrides"],
        "model_overrides": fd["model_overrides"],
        "schedule_overrides": fd["schedule_overrides"],
    })

fingerprints.sort(key=lambda x: -x["total_overrides"])

print(f"\nTop 5 customizers:")
for fp in fingerprints[:5]:
    print(f"  {fp['fork']}: {fp['total_overrides']} overrides (enabled_diff={fp['enabled_diff']}, var={fp['var_overrides']}, model={fp['model_overrides']}, sched={fp['schedule_overrides']})")

# Top divergence table (appendix)
divergence_table = sorted(
    [(s, d) for s, d in skill_divergence.items() if d["total_signal"] > 0],
    key=lambda x: -x[1]["total_signal"]
)

print(f"\nTop diverged skills (appendix):")
for s, d in divergence_table[:30]:
    print(f"  {s}: enable_diff={d['forks_enabled_count'] if not d['up_enabled'] else d['forks_disabled_count']}, var={d['var_override_count']}, model={d['model_override_count']}, sched={d['schedule_override_count']}")

# Output JSON for further processing
output = {
    "n_active": n_active,
    "n_configured": n_configured,
    "n_template": n_template,
    "n_unreadable": n_unreadable,
    "DEFAULT_FLIP_ENABLE": DEFAULT_FLIP_ENABLE,
    "DEFAULT_FLIP_DISABLE": DEFAULT_FLIP_DISABLE,
    "MODEL_CONSENSUS": MODEL_CONSENSUS,
    "VAR_HOTSPOT": VAR_HOTSPOT,
    "EMERGING": EMERGING,
    "fingerprints": fingerprints[:10],
    "divergence_table": [(s, d) for s, d in divergence_table[:30]],
}

import json as _json
with open("/tmp/fork_digest_output.json", "w") as f:
    _json.dump(output, f, indent=2)
print("\nOutput saved to /tmp/fork_digest_output.json")
