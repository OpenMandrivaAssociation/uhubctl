Name:          uhubctl
Version:       2.6.0
Release:       1
Summary:       USB hub per-port power control
License:       GPL-2.0
URL:           https://github.com/mvp/%{name}
Source0:       https://github.com/mvp/%{name}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires: pkgconfig(libusb-1.0)

%description
uhubctl is utility to control USB power per-port on smart USB hubs. Smart hub
is defined as one that implements per-port power switching.

%prep
%autosetup -p1

%build
%make_build

%install
%make_install sbindir=%{_sbindir}

%check
%{buildroot}%{_sbindir}/%{name} --version

%files
%license COPYING LICENSE
%doc README.md
%{_sbindir}/%{name}
