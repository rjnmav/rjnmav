# Hi, I'm Rajan

I'm a software engineer in Gujarat, India. I work mostly in Python on Linux: systemd and D-Bus tooling in my own time, and computer vision systems on edge devices at work.

## ServiceDeck

[**ServiceDeck**](https://github.com/rjnmav/ServiceDeck) is my main open-source project, a systemd service manager for your own machine and your Linux servers. It has a desktop app and a scriptable command line.

- Talks to systemd directly over D-Bus, with no `systemctl` subprocesses
- Manages remote hosts over SSH with nothing to install on the server
- Edits unit files through drop-in overrides, and rolls back if systemd rejects the change
- Ships as a `.deb` for Ubuntu 22.04+ and Debian 12+, with updates through a signed APT repository

[Download the latest release](https://github.com/rjnmav/ServiceDeck/releases/latest) · [Read the docs](https://github.com/rjnmav/ServiceDeck/tree/main/docs)

## At work

At WebOccult Technologies I designed and own an industrial visual inspection platform that runs on NVIDIA Jetson boards and mini PCs at client sites. It connects cameras, GPIO/PLC triggers, model inference and output devices in one pipeline.

The problems I enjoy most there are about concurrency and performance. I cut per-image latency from 2–3 s to under 1 s, moved large image writes to a separate process using shared memory, and fixed a memory leak so the app stays stable over weeks of running.

## Also

- [**docker-handbook**](https://github.com/rjnmav/docker-handbook): my Docker notes as an Obsidian vault, from namespaces and cgroups to Compose
- [**IEEE paper**](https://ieeexplore.ieee.org/document/10551145/): co-author, on deploying intelligent agents for coverage in large-scale IoT networks (InCACCT 2024)

## Tools I use

**Languages:** Python, C++, Bash<br>
**Linux:** systemd, D-Bus, Polkit, Debian packaging, Docker, GitHub Actions<br>
**Python:** asyncio, multiprocessing, FastAPI, Flask, PySide6, pytest<br>
**Vision and edge:** ONNX Runtime, PyTorch, OpenCV, NVIDIA Jetson, GigE Vision

## Contact

[LinkedIn](https://www.linkedin.com/in/rajan1743/)
