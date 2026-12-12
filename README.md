# ProjectMIRROR
ProjectMIRROR is UnknownDotOrg's first ARG made in Python.
As of right now, it is not finished yet: it's a WIP (Work In Progress).

## Downloading
Just use `git clone [GITHUB REPO URL].git`. If you don't have Git, install it with those commands:

### Windows
Using winget tool: Install winget tool [https://docs.microsoft.com/en-us/windows/package-manager/winget]  if you don't already have it, then type this command in command prompt or Powershell:  `winget install --id Git.Git -e --source winget`

Using Chocolatey:  Install Chocolatey [https://chocolatey.org/] if you don't already have it, then run:  `choco install git`

### Windows: Other Git for Windows downloads
Standalone Installer: `https://github.com/git-for-windows/git/releases/download/v2.56.1.windows.2/Git-2.56.1.2-64-bit.exe` or `https://github.com/git-for-windows/git/releases/download/v2.56.1.windows.2/Git-2.56.1.2-arm64.exe`

Portable ("thumbdrive edition"): `https://github.com/git-for-windows/git/releases/download/v2.56.1.windows.2/PortableGit-2.56.1.2-64-bit.7z.exe` or `https://github.com/git-for-windows/git/releases/download/v2.56.1.windows.2/PortableGit-2.56.1.2-arm64.7z.exe`

### macOS
Homebrew: Install homebrew [https://brew.sh/] if you don't already have it, then:  `brew install git`

MacPorts:  Install MacPorts [https://www.macports.org/] if you don't already have it, then: `sudo port install git`

Binary installer: Tim Harper provided an installer for Git until version 2.33.0 / 2021. These installers are no longer linked from here because there are no updates since that version, nor are there plans to provide any. 

Installing git-gui: If you would like to install git-gui [https://git-scm.com/docs/git-gui/] and gitk [https://git-scm.com/docs/gitk/], git's commit GUI and interactive history browser, you can do so using homebrew [https://brew.sh/]: `brew install git-gui`

### Linux
Debian/Ubuntu: For the latest stable version for your release of Debian/Ubuntu: `apt-get install git`; For Ubuntu, this PPA provides the latest stable upstream Git version: `add-apt-repository ppa:git-core/ppa`; `apt update; apt install git`

Fedora: `yum install git` (up to Fedora 21); `dnf install git` (Fedora 22 and later)

Gentoo: `emerge --ask --verbose dev-vcs/git`

Arch Linux: `pacman -S git`

openSUSE: `zypper install git`

Mageia: `urpmi git`

Nix/NixOS: `nix-env -i git`

FreeBSD: `pkg install git`

Solaris 9/10/11 (OpenCSW [https://www.opencsw.org/]): `pkgutil -i git`

Solaris 11 Express, OpenIndiana: `pkg install developer/versioning/git`

OpenBSD: `pkg_add git`

Alpine: `apk add git`

Red Hat Enterprise Linux, Oracle Linux, CentOS, Scientific Linux, et al.: RHEL and derivatives typically ship older versions of git. You can download a tarball [https://www.kernel.org/pub/software/scm/git/]  and build from source, or use a 3rd-party repository such as the IUS Community Project [https://ius.io/] to obtain a more recent version of git.

SliTaz: `tazpkg get-install git`

### Build from Source
Tarballs: To build from source, you can find tarballs on kernel.org [https://www.kernel.org/pub/software/scm/git/]. The latest version is 2.56.1 [https://www.kernel.org/pub/software/scm/git/git-2.56.1.tar.gz].

Browse source: To browse the source repository, you can visit: https://git.kernel.org/pub/scm/git/git.git ; https://github.com/git/git ; https://gitlab.com/git-scm/git

Git clone: If you already have a version of Git installed, you can clone the Git repository: `git clone https://git.kernel.org/pub/scm/git/git.git`; `git clone https://github.com/git/git.git`; `git clone https://gitlab.com/git-scm/git.git`


PS: those download methods are from the official Git website [https://www.git-scm.com]. I did *NOT* make any of this up, okay?

## Launching ProjectMIRROR
Use the command `python3 main.py`to launch it. I'm too lazy to put the Python3 download links so figure it out yourself lol sry

## Warnings
Do NOT look at the code of ProjectMIRROR to cheat: it could ruin the experience!
But I'm not your mom or dad, so DO WHATEVER THE HECK YOU WANT!
