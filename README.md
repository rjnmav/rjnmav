<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Rajan Panchal, software engineer working in Python on Linux. Creator of ServiceDeck, an open-source manager for systemd services.">
</picture>

## Hey, I'm Rajan 👋

I'm a software engineer from Gujarat, India. I've used Linux for more than six years, and at some point I stopped just using it and started wanting to know how it works underneath: services, D-Bus, processes, all of it. Most of what I build comes from that.

By day I work at WebOccult Technologies, building Python software that runs factory inspection cameras on NVIDIA Jetsons and mini PCs. I like the hard parts best: threads, shared memory, and finding out why something is slow.

In my own time, I build **ServiceDeck**.

## ServiceDeck

**See and control every systemd service, on your own computer and your Linux servers, from one window.**

<p>
<a href="https://github.com/rjnmav/ServiceDeck">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/servicedeck-dark.png">
  <img src="assets/servicedeck-light.png" width="100%" alt="ServiceDeck showing the services on a remote server called web1, with live CPU, memory and disk use for nginx. Demo data.">
</picture>
</a>
</p>

| | |
|:--|:--|
| 🖥️ **All your machines** | Manage remote hosts over SSH, with nothing to install on them |
| ⚡ **Live status** | See services change state, crash or recover as it happens |
| 📜 **Logs and resources** | Follow the journal and watch CPU, memory and disk for each service |
| 🛟 **Safe edits** | Change unit files with automatic rollback if systemd rejects them |
| ⌨️ **Command line too** | The `servicedeck` command does the same jobs, with JSON output for scripts |

### [⬇ Download for Ubuntu and Debian](https://github.com/rjnmav/ServiceDeck/releases/latest) &nbsp;·&nbsp; [Source code](https://github.com/rjnmav/ServiceDeck) &nbsp;·&nbsp; [Documentation](https://github.com/rjnmav/ServiceDeck/tree/main/docs)

<details>
<summary><b>How it went from a script to this</b></summary>
<br>

It started as a small script. I wanted to learn C++, so I turned it into a Qt desktop app. Then I needed it on a machine with no display, so I wrote a terminal version in Python.

Now I had two apps doing the same job, and neither could reach my other machines. So I started again with one backend that any client can talk to, and added remote hosts over SSH. It talks to systemd directly over D-Bus and never shells out to `systemctl`.

</details>

If you run Linux servers, give it a try. [Bug reports and ideas](https://github.com/rjnmav/ServiceDeck/issues) are very welcome, and a ⭐ helps other people find it.

## More from me

- 🐳 [**docker-handbook**](https://github.com/rjnmav/docker-handbook): what I learned about Docker, from kernel namespaces up to Compose, as an Obsidian vault
- 📄 [**IEEE paper**](https://ieeexplore.ieee.org/document/10551145/): I designed the core algorithm for placing intelligent agents across large IoT networks

**Tools I use:** Python · C++ · Bash · FastAPI · PySide6 · D-Bus · Docker · ONNX Runtime · OpenCV

**Say hello:** [LinkedIn](https://www.linkedin.com/in/rajan1743/)
