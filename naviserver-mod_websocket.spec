%{!?directory:%define directory /usr}

%define buildroot %{_tmppath}/%{name}
%define packagename websocket

Name:          naviserver-mod_websocket
Summary:       NaviServer websocket module
Version:       0.3
Release:       1
License:       MPL-1.1
Group:         Productivity/Networking/Web/Servers
Source:        %{packagename}.tar.gz
Patch0:        hostname.patch
URL:           https://sourceforge.net/projects/naviserver/
BuildRequires: make
BuildRequires: naviserver
BuildRequires: naviserver-devel
Requires:      tcl >= 8.6
Requires:      naviserver
Requires:      nsf
BuildRoot:     %{buildroot}

%description
This is a NaviServer module that implements WebSockets for NaviServer and
provides an API for it.

%prep
%setup -q -n %{packagename}
%patch 0

%build

%install
mkdir -p %{buildroot}/var/lib/naviserver/tcl
make DESTDIR=%{buildroot} NAVISERVER=/var/lib/naviserver install

%clean
rm -rf %buildroot

%files
%dir %attr(-,nsadmin,nsadmin) /var/lib/naviserver
%defattr(-,nsadmin,nsadmin)
/var/lib/naviserver/tcl/websocket
