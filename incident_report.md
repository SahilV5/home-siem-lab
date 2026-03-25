# Incident Report — SSH Brute Force Attack
**Date:** 2026-03-23  
**Analyst:** Sahil Vora  
**Severity:** High  
**Status:** Contained (Simulated)

## Executive Summary
A brute-force SSH attack from IP 192.168.1.105 targeted 
ubuntu-server at 02:14 AM. The attacker made 47 failed 
login attempts over ~2.5 minutes before successfully 
authenticating as root at 02:16:31 AM.

## Timeline
- 02:14:00 — First failed SSH attempt from 192.168.1.105
- 02:14–02:16 — 47 failed login attempts (avg. 3s apart)
- 02:16:31 — Successful root login from same IP

## Indicators of Compromise (IOCs)
- Attacker IP: 192.168.1.105
- Target accounts: root, admin, ubuntu, user, pi
- Pattern: Rapid sequential attempts, automated timing

## MITRE ATT&CK Mapping
- T1110.001 — Brute Force: Password Guessing
- T1078 — Valid Accounts (post successful login)

## Recommended Response
1. Block 192.168.1.105 at the firewall immediately
2. Rotate root password, disable root SSH login
3. Enable key-based authentication only
4. Review all root activity after 02:16:31
