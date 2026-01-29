
# Cybersecurity Deception System (CDS)

A practical cybersecurity project demonstrating deception-based defense techniques using a virtualized environment.

## Project Overview

The **Cybersecurity Deception System (CDS)** is designed to detect and analyze cyber attacks by deploying deceptive components such as honeypots and decoy services. The project is implemented using **Oracle VirtualBox**, with **Kali Linux** acting as the attacker and **Ubuntu Linux** acting as the defender.

All attack simulations are performed in an isolated environment to safely study attacker behavior and defensive responses.

## Environment Setup

This project uses two virtual machines running on Oracle VirtualBox:

* **Attacker:** Kali Linux
* **Defender:** Ubuntu Linux

Both VMs are configured on the same virtual network to enable controlled attack simulations.

## Network Setup

The network configuration uses **Oracle VirtualBox adapters** to ensure connectivity while maintaining isolation from the host and external networks.

* **NAT Adapter**

  * Provides internet access to both Kali and Ubuntu virtual machines
  * Used for installing updates, tools, and dependencies

* **Host-Only Adapter**

  * Enables direct communication between the Kali (attacker) and Ubuntu (defender) machines
  * Ensures attacks are contained within the virtual lab environment
  * Prevents exposure to external networks

Both adapters are enabled on each virtual machine to support internet access and secure internal communication simultaneously.

## Architecture

* **Kali Linux (Attacker)**

  * Performs scanning, reconnaissance, and attack simulations
  * Tools: Nmap, Metasploit, Hydra, Nikto

* **Ubuntu Linux (Defender)**

  * Hosts deception services (honeypots/decoys)
  * Monitors and logs suspicious activity

* **Oracle VirtualBox**

  * Provides virtualization and network isolation

## Features

* Honeypot-based deception mechanism
* Early detection of unauthorized access attempts
* Detailed logging of attacker activities
* Low false positives
* Safe testing using virtual machines

## Attack Simulation

The attacker machine performs:

* Port scanning
* Brute-force attempts
* Service exploitation attempts

Any interaction with deception components on the defender machine is logged for analysis.

## Tools & Technologies

* Oracle VirtualBox
* Kali Linux
* Ubuntu Linux
* Honeypot tools (e.g., Cowrie)
* Bash / Python (optional for automation)

## How to Run

1. Install Oracle VirtualBox
2. Create two VMs: Kali Linux and Ubuntu Linux
3. Configure both VMs on the same network
4. Set up deception services on Ubuntu
5. Launch attacks from Kali and monitor logs on Ubuntu

## Use Cases

* Cybersecurity academic projects
* Ethical hacking and defense labs
* Understanding attacker behavior
* Demonstrating deception-based security

## Conclusion

This project demonstrates how deception-based cybersecurity techniques can be effectively implemented using a virtualized lab environment. By combining Kali Linux as the attacker and Ubuntu Linux as the defender within Oracle VirtualBox, the system provides a safe and practical way to study attack patterns, monitor malicious behavior, and evaluate defensive responses.The use of NAT and Host-Only Adapter networking ensures both internet connectivity and secure internal communication, making the setup suitable for academic learning, hands-on experimentation, and showcasing practical cybersecurity skills on GitHub.
