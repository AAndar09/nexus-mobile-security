# ADR 0004: Retain stock Android for baseline

Status: Accepted | Date: 2026-12-06

Context: The Samsung S10+ is available; exact OS, patch level and bootloader state are unknown.

Options: Root/custom OS; custom handset; use browser and standard Android networking.

Decision: Use standard Android capabilities and the existing Pi-hole admin interface. No root, bootloader unlock or OS replacement required. Optional native interface must respect platform permissions.

Consequences: Lower complexity and fewer changes to user data; system-wide repair and log access are limited. Verify device security support separately; filtering does not resolve unpatched OS vulnerabilities.
