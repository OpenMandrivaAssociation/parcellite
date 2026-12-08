Summary:	Lightweight GTK+ clipboard manager
Name:		parcellite
Version:	1.2.6
Release:	1
Group:		Graphical desktop/GNOME 
License:	GPLv3+
Url:		https://github.com/ZaWertun/parcellite
# GitHub tag archive. The lookaside name matches the archive root.
# https://github.com/ZaWertun/parcellite/archive/refs/tags/1.2.6.tar.gz
Source0:	%{name}-%{version}.tar.gz
BuildSystem:	cmake
BuildRequires:	desktop-file-utils
BuildRequires:	gettext
BuildRequires:	pkgconfig(gtk+-2.0)
BuildRequires:	pkgconfig(x11)

%description
Parcellite is a lightweight GTK+ clipboard manager. This is a stripped
down, basic-features-only clipboard manager with a small memory footprint
for those who like simplicity.

%install -a
install -D -m644 data/%{name}.desktop %{buildroot}%{_sysconfdir}/xdg/autostart/%{name}-startup.desktop

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%doc AUTHORS COPYING ChangeLog README.md
%config(noreplace) %{_sysconfdir}/xdg/autostart/%{name}-startup.desktop
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/*/apps/%{name}.*
%{_datadir}/locale/*/LC_MESSAGES/%{name}.mo
%{_mandir}/man1/%{name}.1*

