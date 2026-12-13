# Building my security lab

> Status: draft — replace this outline with the full post.

## Hook

You don't need expensive gear to learn security — a laptop, two VMs, and a
couple of open-source tools cover most of the fundamentals.

## What I built

- Hypervisor: VirtualBox / VMware / Hyper-V
- Attacker VM: Kali
- Targets: Metasploitable / DVWA in Docker / Windows eval VM
- Isolated host-only network (no internet on the target network)

## Steps

1. Create the host-only / internal network.
2. Install the attacker VM and targets.
3. Snapshot everything before you break it.
4. Document each lab as a writeup in `../writeups/`.

## What went wrong

- TODO: networking (host-only adapter picks wrong subnet, etc.)

## What I'd do differently

- TODO

## Links

- Notes: `../notes/`
- Example writeup: `../writeups/`
