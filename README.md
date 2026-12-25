<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Rajan Panchal, software engineer working in Python on Linux. Creator of ServiceDeck, an open-source manager for systemd services.">
</picture>

## Hey, I'm Rajan 👋

I'm a software engineer from Gujarat, India. I've used Linux for more than six years, and at some point I stopped just using it and started wanting to know how it works underneath: services, D-Bus, processes, all of it. Most of what I build comes from that.

I like the hard parts best: threads, shared memory, and finding out why something is slow.

My main project is **ServiceDeck**.

## ServiceDeck

**See and control every systemd service, on your own computer and your Linux servers, from one window.**

Most of what runs in the background on a Linux machine is a systemd service: web servers, databases, your own scripts. Looking after them usually means remembering `systemctl` and `journalctl` commands, then doing it all again over SSH on each server. ServiceDeck puts it in one place.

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
| 🎛️ **Full control** | Start, stop, restart, enable, disable or mask any service, and create new ones |
| ⚡ **Live status** | See services change state, crash or recover as it happens |
| 📜 **Logs and resources** | Follow the journal and watch CPU, memory and disk for each service |
| 🔔 **Failure alerts** | Watch a service on any host and get a desktop notification if it fails |
| 🛟 **Safe edits** | Change unit files with automatic rollback if systemd rejects them |
| 🔒 **Secure by design** | Runs as your user, asks for admin rights only when needed, never stores passwords |
| ⌨️ **Command line too** | The `servicedeck` command does the same jobs, with JSON output for scripts |

### [⬇ Download for Ubuntu and Debian](https://github.com/rjnmav/ServiceDeck/releases/latest) &nbsp;·&nbsp; [Source code](https://github.com/rjnmav/ServiceDeck) &nbsp;·&nbsp; [Documentation](https://github.com/rjnmav/ServiceDeck/tree/main/docs)

**Prefer the terminal?**

```bash
servicedeck list --system --failed               # what's broken?
servicedeck logs nginx -f --system               # follow its logs
servicedeck restart nginx --host web1 --system   # restart it on another server
```

<details>
<summary><b>How it works inside</b></summary>
<br>

A small backend runs as your user and starts only when it's needed. The desktop app and the command line both use its REST API over a private Unix socket. Every action is a direct D-Bus call to systemd, not a `systemctl` command behind the scenes.

For a remote server, the backend sends a small agent over SSH and runs it from memory. The server only needs SSH and Python 3.10 or newer.

</details>

<details>
<summary><b>How it went from a script to this</b></summary>
<br>

It started as a small script. I wanted to learn C++, so I turned it into a Qt desktop app. Then I needed it on a machine with no display, so I wrote a terminal version in Python.

Now I had two apps doing the same job, and neither could reach my other machines. So I started again with one backend that any client can talk to, and added remote hosts over SSH.

</details>

If you run Linux servers, give it a try. [Bug reports and ideas](https://github.com/rjnmav/ServiceDeck/issues) are very welcome, and a ⭐ helps other people find it.

## More from me

- 🐳 [**docker-handbook**](https://github.com/rjnmav/docker-handbook): what I learned about Docker, from kernel namespaces up to Compose, as an Obsidian vault
- 📄 [**IEEE paper**](https://ieeexplore.ieee.org/document/10551145/): I designed the core algorithm for placing intelligent agents across large IoT networks

## Tools I use

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/tools-dark.svg">
  <img src="assets/tools-light.svg" width="100%" alt="Python, C++, Bash, FastAPI, Qt and PySide6, Linux and systemd, D-Bus, Docker, GitHub Actions, Debian packages, ONNX Runtime and OpenCV.">
</picture>

<br>

**Say hello:** [LinkedIn](https://www.linkedin.com/in/rajan1743/)
