#
# Conditional build:
%bcond_without	static_libs	# static libraries

Summary:	Tools for the NILFS filesystem
Summary(pl.UTF-8):	Narzędzia do systemu plików NILFS
Name:		nilfs-utils
Version:	2.3.1
Release:	1
License:	GPL v2+
Group:		Applications/System
Source0:	https://nilfs.sourceforge.io/download/%{name}-%{version}.tar.bz2
# Source0-md5:	96a654d8839155c1a6a767c68025e7b1
URL:		https://nilfs.sourceforge.io/
BuildRequires:	autoconf >= 2.60
BuildRequires:	automake
BuildRequires:	libblkid-devel
BuildRequires:	libmount-devel
BuildRequires:	libtool >= 2:2.4
BuildRequires:	libuuid-devel
BuildRequires:	pkgconfig
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
NILFS is a log-structured file system supporting versioning of the
entire file system and continuous snapshotting which allows users to
even restore files mistakenly overwritten or destroyed just a few
seconds ago.

This package provides utilities for NILFS.

%description -l pl.UTF-8
NILFS to system plików o strukturze logu, obsługujący wersjonowanie
całego systemu plików i ciągłe migawki, co pozwala użytkownikom
odtwarzać nawet pliki przez pomyłkę nadpisane lub zniszczone kilka
sekund wcześniej.

Ten pakiet dostarcza narzędzia do systemu plików NILFS.

%package devel
Summary:	Header files for NILFS library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki NILFS
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	libuuid-devel%{?_isa}

%description devel
Header files for NILFS library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki NILFS.

%package static
Summary:	Static NILFS library
Summary(pl.UTF-8):	Statyczna biblioteka NILFS
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static NILFS library.

%description static -l pl.UTF-8
Statyczna biblioteka NILFS.

%prep
%setup -q

%build
%{__libtoolize}
%{__aclocal} -I m4
%{__autoconf}
%{__autoheader}
%{__automake}
# selinux is disabled when libmount is used
%configure \
	%{?with_static_libs:--enable-static} \
	--with-blkid \
	--with-libmount \
	--without-selinux
%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

# obsoleted by pkg-config
%{__rm} $RPM_BUILD_ROOT%{_libdir}/libnilfs*.la

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog
%config(noreplace) %verify(not md5 mtime size) %{_sysconfdir}/nilfs_cleanerd.conf
%attr(755,root,root) /sbin/mkfs.nilfs2
%attr(755,root,root) /sbin/mount.nilfs2
%attr(755,root,root) /sbin/nilfs_cleanerd
%attr(755,root,root) /sbin/umount.nilfs2
%attr(755,root,root) %{_sbindir}/nilfs-clean
%attr(755,root,root) %{_sbindir}/nilfs-resize
%attr(755,root,root) %{_sbindir}/nilfs-tune
%attr(755,root,root) %{_bindir}/chcp
%attr(755,root,root) %{_bindir}/dumpseg
%attr(755,root,root) %{_bindir}/lscp
%attr(755,root,root) %{_bindir}/lssu
%attr(755,root,root) %{_bindir}/mkcp
%attr(755,root,root) %{_bindir}/rmcp
%{_libdir}/libnilfs.so.*.*.*
%ghost %{_libdir}/libnilfs.so.3
%{_libdir}/libnilfsgc.so.*.*.*
%ghost %{_libdir}/libnilfsgc.so.3
%{_mandir}/man1/lscp.1*
%{_mandir}/man1/lssu.1*
%{_mandir}/man5/nilfs_cleanerd.conf.5*
%{_mandir}/man8/chcp.8*
%{_mandir}/man8/dumpseg.8*
%{_mandir}/man8/mkcp.8*
%{_mandir}/man8/mkfs.nilfs2.8*
%{_mandir}/man8/mount.nilfs2.8*
%{_mandir}/man8/nilfs.8*
%{_mandir}/man8/nilfs-clean.8*
%{_mandir}/man8/nilfs-resize.8*
%{_mandir}/man8/nilfs-tune.8*
%{_mandir}/man8/nilfs_cleanerd.8*
%{_mandir}/man8/rmcp.8*
%{_mandir}/man8/umount.nilfs2.8*

%files devel
%defattr(644,root,root,755)
%{_libdir}/libnilfs.so
%{_libdir}/libnilfsgc.so
%{_includedir}/nilfs*.h
%{_pkgconfigdir}/nilfs.pc
%{_pkgconfigdir}/nilfsgc.pc

%if %{with static_libs}
%files static
%defattr(644,root,root,755)
%{_libdir}/libnilfs.a
%{_libdir}/libnilfsgc.a
%endif
