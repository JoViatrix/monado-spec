%global commit 381127a
%global datetimever 202701020452381127a

Name: monado
Version: 202701020452381127a
Release: 1%{?dist}
Summary: Monado - XR Runtime (XRT)

License: bsl-1.0
URL: https://monado.freedesktop.org/
Source0: https://gitlab.freedesktop.org/monado/monado/-/archive/%{commit}/monado-%{commit}.tar.gz

BuildRequires: cmake >= 3.13
BuildRequires: gcc-c++
BuildRequires: python3 >= 3.6
BuildRequires: pkgconfig(vulkan)
BuildRequires: pkgconfig(eigen3)
BuildRequires: mesa-libGL-devel
BuildRequires: pkgconfig(libusb-1.0)
BuildRequires: pkgconfig(libudev)
BuildRequires: pkgconfig(openhmd) >= 0.3.0
BuildRequires: pkgconfig(opencv)
BuildRequires: pkgconfig(libuvc)
BuildRequires: pkgconfig(libjpeg)
BuildRequires: pkgconfig(bluez)
BuildRequires: pkgconfig(sdl2)
BuildRequires: pkgconfig(xrandr)
BuildRequires: pkgconfig(realsense2)
BuildRequires: pkgconfig(libcjson)
BuildRequires: pkgconfig(zlib)
BuildRequires: pkgconfig(libonnxruntime)
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gstreamer-app-1.0)
BuildRequires: pkgconfig(gstreamer-video-1.0)
BuildRequires: pkgconfig(xcb)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: glslc
BuildRequires: pkgconfig(glslang)
BuildRequires: hidapi-devel
BuildRequires: libv4l-devel
BuildRequires: libsurvive-devel
BuildRequires: pkgconfig(percetto)
BuildRequires: pkgconfig(wayland-protocols)
BuildRequires: pkgconfig(openvr)
BuildRequires: dbus-devel
BuildRequires: libbsd-devel

Requires: opencv-videoio >= 4.11.0
Requires: basalt-monado

Conflicts: monado-constellation


%description
Monado is an open source XR runtime delivering immersive experiences such as VR
and AR on on mobile, PC/desktop, and any other device
(because gosh darn people come up with a lot of weird hardware).
Monado aims to be a complete and conforming implementation of the OpenXR API made by Khronos.
The project currently is being developed for GNU/Linux and aims to support other operating
systems in the near future.
"Monado" has no specific meaning and is just a name.

%prep
%autosetup -n %{name}-%{commit}

%build
%cmake -DBUILD_DOC:BOOL=OFF
%cmake_build

%install
%cmake_install


%check


%files
%license
%doc

%dir %{_includedir}/monado
%dir %{_datadir}/openxr
%dir %{_datadir}/steamvr-monado

%{_prefix}/lib/systemd/user/monado.service
%{_prefix}/lib/systemd/user/monado.socket

%{_bindir}/monado-cli
%{_bindir}/monado-ctl
%{_bindir}/monado-service
%{_bindir}/monado-gui

%{_includedir}/monado/*

%{_libdir}/libmonado.so*
%{_libdir}/libopenxr_monado.so

%{_datadir}/openxr/*
%{_datadir}/steamvr-monado/*

%{_datadir}/st-openvr/*


%changelog
* Sat Jan 02 2027 GitHub Actions <actions@github.com> - 202701020452381127a-1
- Auto-update to Monado commit 381127a

* Fri Jan 01 2027 GitHub Actions <actions@github.com> - 202701010523bd5168b-1
- Auto-update to Monado commit bd5168b

* Thu Dec 31 2026 GitHub Actions <actions@github.com> - 20261231050034fea98-1
- Auto-update to Monado commit 34fea98

* Wed Dec 30 2026 GitHub Actions <actions@github.com> - 2026123004561e59add-1
- Auto-update to Monado commit 1e59add

* Tue Dec 29 2026 GitHub Actions <actions@github.com> - 20261229055594c0001-1
- Auto-update to Monado commit 94c0001

* Mon Dec 28 2026 GitHub Actions <actions@github.com> - 202612280448911f0a1-1
- Auto-update to Monado commit 911f0a1

* Fri Dec 25 2026 GitHub Actions <actions@github.com> - 2026122504407016022-1
- Auto-update to Monado commit 7016022

* Thu Dec 24 2026 GitHub Actions <actions@github.com> - 2026122404535fbb774-1
- Auto-update to Monado commit 5fbb774

* Wed Dec 23 2026 GitHub Actions <actions@github.com> - 202612230448e0c8841-1
- Auto-update to Monado commit e0c8841

* Tue Dec 22 2026 GitHub Actions <actions@github.com> - 202612220536f5450a3-1
- Auto-update to Monado commit f5450a3

* Sun Dec 20 2026 GitHub Actions <actions@github.com> - 2026122003403bb5acd-1
- Auto-update to Monado commit 3bb5acd

* Sat Dec 19 2026 GitHub Actions <actions@github.com> - 202612190352c01b327-1
- Auto-update to Monado commit c01b327

* Fri Dec 18 2026 GitHub Actions <actions@github.com> - 2026121803564cec3bb-1
- Auto-update to Monado commit 4cec3bb

* Thu Dec 17 2026 GitHub Actions <actions@github.com> - 2026121704405a94cf1-1
- Auto-update to Monado commit 5a94cf1

* Wed Dec 16 2026 GitHub Actions <actions@github.com> - 202612161059d5f9ad8-1
- Auto-update to Monado commit d5f9ad8

* Sat Dec 12 2026 GitHub Actions <actions@github.com> - 2026121213415654211-1
- Auto-update to Monado commit 5654211

* Thu Dec 10 2026 GitHub Actions <actions@github.com> - 2026121012591b8f8c5-1
- Auto-update to Monado commit 1b8f8c5

* Tue Dec 08 2026 GitHub Actions <actions@github.com> - 20261208095007c0fe1-1
- Auto-update to Monado commit 07c0fe1

* Sat Dec 05 2026 GitHub Actions <actions@github.com> - 202612050600cdfc873-1
- Auto-update to Monado commit cdfc873

* Fri Dec 04 2026 GitHub Actions <actions@github.com> - 202612041257525c6c8-1
- Auto-update to Monado commit 525c6c8

* Thu Dec 03 2026 GitHub Actions <actions@github.com> - 2026120323466ee7965-1
- Auto-update to Monado commit 6ee7965

* Wed Dec 02 2026 GitHub Actions <actions@github.com> - 2026120220044251aa9-1
- Auto-update to Monado commit 4251aa9

* Tue Dec 01 2026 GitHub Actions <actions@github.com> - 202612011416b5c70e1-1
- Auto-update to Monado commit b5c70e1

* Sat Nov 28 2026 GitHub Actions <actions@github.com> - 20261128061855a136f-1
- Auto-update to Monado commit 55a136f

* Wed Nov 25 2026 GitHub Actions <actions@github.com> - 202611250659ce2b721-1
- Auto-update to Monado commit ce2b721

* Sat Nov 21 2026 GitHub Actions <actions@github.com> - 2026112105382069b76-1
- Auto-update to Monado commit 2069b76

* Fri Nov 20 2026 GitHub Actions <actions@github.com> - 20261120054336a2284-1
- Auto-update to Monado commit 36a2284

* Tue Nov 17 2026 GitHub Actions <actions@github.com> - 202611170634cfe34f7-1
- Auto-update to Monado commit cfe34f7

* Sun Nov 15 2026 GitHub Actions <actions@github.com> - 2026111504499dc151c-1
- Auto-update to Monado commit 9dc151c

* Sat Nov 14 2026 GitHub Actions <actions@github.com> - 2026111404560267094-1
- Auto-update to Monado commit 0267094

* Fri Nov 13 2026 GitHub Actions <actions@github.com> - 202611130503798171d-1
- Auto-update to Monado commit 798171d

* Thu Nov 12 2026 GitHub Actions <actions@github.com> - 202611120545cb6a2ca-1
- Auto-update to Monado commit cb6a2ca

* Wed Nov 11 2026 GitHub Actions <actions@github.com> - 2026111104437336a90-1
- Auto-update to Monado commit 7336a90

* Tue Nov 10 2026 GitHub Actions <actions@github.com> - 2026111005564f5025c-1
- Auto-update to Monado commit 4f5025c

* Sun Nov 08 2026 GitHub Actions <actions@github.com> - 2026110804283acbda6-1
- Auto-update to Monado commit 3acbda6

* Sat Nov 07 2026 GitHub Actions <actions@github.com> - 20261107043929536cc-1
- Auto-update to Monado commit 29536cc

* Fri Nov 06 2026 GitHub Actions <actions@github.com> - 2026110605062b7f5cb-1
- Auto-update to Monado commit 2b7f5cb

* Thu Nov 05 2026 GitHub Actions <actions@github.com> - 202611050506ee03722-1
- Auto-update to Monado commit ee03722

* Wed Nov 04 2026 GitHub Actions <actions@github.com> - 2026110404517670e0b-1
- Auto-update to Monado commit 7670e0b

* Tue Nov 03 2026 GitHub Actions <actions@github.com> - 2026110305227aa2d55-1
- Auto-update to Monado commit 7aa2d55

* Mon Nov 02 2026 GitHub Actions <actions@github.com> - 202611020426db1903b-1
- Auto-update to Monado commit db1903b

* Sun Nov 01 2026 GitHub Actions <actions@github.com> - 202611010424fa080d8-1
- Auto-update to Monado commit fa080d8

* Sat Oct 31 2026 GitHub Actions <actions@github.com> - 202610310402b1174ee-1
- Auto-update to Monado commit b1174ee

* Fri Oct 30 2026 GitHub Actions <actions@github.com> - 202610300423a1cf147-1
- Auto-update to Monado commit a1cf147

* Thu Oct 29 2026 GitHub Actions <actions@github.com> - 20261029042359be345-1
- Auto-update to Monado commit 59be345

* Wed Oct 28 2026 GitHub Actions <actions@github.com> - 202610280359c9283f1-1
- Auto-update to Monado commit c9283f1

* Tue Oct 27 2026 GitHub Actions <actions@github.com> - 202610270343058afc7-1
- Auto-update to Monado commit 058afc7

* Sun Oct 25 2026 GitHub Actions <actions@github.com> - 20261025031204521d3-1
- Auto-update to Monado commit 04521d3

* Sat Oct 24 2026 GitHub Actions <actions@github.com> - 202610240317fad2c49-1
- Auto-update to Monado commit fad2c49

* Fri Oct 23 2026 GitHub Actions <actions@github.com> - 20261023032385e7d23-1
- Auto-update to Monado commit 85e7d23

* Thu Oct 22 2026 GitHub Actions <actions@github.com> - 202610220317f50c796-1
- Auto-update to Monado commit f50c796

* Wed Oct 21 2026 GitHub Actions <actions@github.com> - 20261021031970301e2-1
- Auto-update to Monado commit 70301e2

* Tue Oct 20 2026 GitHub Actions <actions@github.com> - 2026102003245bca1ef-1
- Auto-update to Monado commit 5bca1ef

* Mon Oct 19 2026 GitHub Actions <actions@github.com> - 20261019031534584b3-1
- Auto-update to Monado commit 34584b3

* Sun Oct 18 2026 GitHub Actions <actions@github.com> - 202610180301eab5ff0-1
- Auto-update to Monado commit eab5ff0

* Sat Oct 17 2026 GitHub Actions <actions@github.com> - 202610170259a4fcaff-1
- Auto-update to Monado commit a4fcaff

* Thu Oct 15 2026 GitHub Actions <actions@github.com> - 2026101503128b25976-1
- Auto-update to Monado commit 8b25976

* Tue Oct 13 2026 GitHub Actions <actions@github.com> - 202610130529e686ba7-1
- Auto-update to Monado commit e686ba7

* Mon Oct 12 2026 GitHub Actions <actions@github.com> - 202610120420741b42f-1
- Auto-update to Monado commit 741b42f

* Sun Oct 11 2026 GitHub Actions <actions@github.com> - 20261011040013b5c13-1
- Auto-update to Monado commit 13b5c13

* Thu Oct 08 2026 GitHub Actions <actions@github.com> - 202610080431ec188bb-1
- Auto-update to Monado commit ec188bb

* Wed Oct 07 2026 GitHub Actions <actions@github.com> - 2026100704197b5894b-1
- Auto-update to Monado commit 7b5894b

* Mon Oct 05 2026 GitHub Actions <actions@github.com> - 202610050404cfa6078-1
- Auto-update to Monado commit cfa6078

* Sat Oct 03 2026 GitHub Actions <actions@github.com> - 20261003034922d5c93-1
- Auto-update to Monado commit 22d5c93

* Thu Oct 01 2026 GitHub Actions <actions@github.com> - 202610010410045931d-1
- Auto-update to Monado commit 045931d

* Tue Sep 29 2026 GitHub Actions <actions@github.com> - 2026092904149950e2a-1
- Auto-update to Monado commit 9950e2a

* Mon Sep 28 2026 GitHub Actions <actions@github.com> - 202609280339e936b6a-1
- Auto-update to Monado commit e936b6a

* Sun Sep 27 2026 GitHub Actions <actions@github.com> - 2026092703402773473-1
- Auto-update to Monado commit 2773473

* Fri Sep 25 2026 GitHub Actions <actions@github.com> - 202609250326ded9842-1
- Auto-update to Monado commit ded9842

* Wed Sep 23 2026 GitHub Actions <actions@github.com> - 2026092303206b41c5b-1
- Auto-update to Monado commit 6b41c5b

* Tue Sep 22 2026 GitHub Actions <actions@github.com> - 202609220319b9883f2-1
- Auto-update to Monado commit b9883f2

* Mon Sep 21 2026 GitHub Actions <actions@github.com> - 202609210320f07dd13-1
- Auto-update to Monado commit f07dd13

* Sat Sep 19 2026 GitHub Actions <actions@github.com> - 202609190308e827deb-1
- Auto-update to Monado commit e827deb

* Wed Sep 16 2026 GitHub Actions <actions@github.com> - 20260916032009741cb-1
- Auto-update to Monado commit 09741cb

* Tue Sep 15 2026 GitHub Actions <actions@github.com> - 2026091503244a711c9-1
- Auto-update to Monado commit 4a711c9

* Sat Sep 12 2026 GitHub Actions <actions@github.com> - 202609120307a6d31c6-1
- Auto-update to Monado commit a6d31c6

* Fri Sep 11 2026 GitHub Actions <actions@github.com> - 202609110300b5394f5-1
- Auto-update to Monado commit b5394f5

* Wed Sep 09 2026 GitHub Actions <actions@github.com> - 20260909030541de71e-1
- Auto-update to Monado commit 41de71e

* Sun Sep 06 2026 GitHub Actions <actions@github.com> - 202609060256f8dfadf-1
- Auto-update to Monado commit f8dfadf

* Sat Sep 05 2026 GitHub Actions <actions@github.com> - 20260905025743dbc78-1
- Auto-update to Monado commit 43dbc78

* Fri Sep 04 2026 GitHub Actions <actions@github.com> - 202609040255efb8cef-1
- Auto-update to Monado commit efb8cef

* Wed Sep 02 2026 GitHub Actions <actions@github.com> - 2026090202531efe13e-1
- Auto-update to Monado commit 1efe13e

* Tue Sep 01 2026 GitHub Actions <actions@github.com> - 20260901033411c04e0-1
- Auto-update to Monado commit 11c04e0

* Sun Aug 30 2026 GitHub Actions <actions@github.com> - 2026083003385b13370-1
- Auto-update to Monado commit 5b13370

* Sat Aug 29 2026 GitHub Actions <actions@github.com> - 2026082905383658636-1
- Auto-update to Monado commit 3658636

* Fri Aug 28 2026 GitHub Actions <actions@github.com> - 202608280932af0ba98-1
- Auto-update to Monado commit af0ba98

* Wed Aug 26 2026 GitHub Actions <actions@github.com> - 202608260109300a332-1
- Auto-update to Monado commit 300a332

* Tue Aug 25 2026 GitHub Actions <actions@github.com> - 20260825010700f6a16-1
- Auto-update to Monado commit 00f6a16

* Fri Aug 21 2026 GitHub Actions <actions@github.com> - 20260821010901c1f6b-1
- Auto-update to Monado commit 01c1f6b

* Wed Aug 19 2026 GitHub Actions <actions@github.com> - 20260819010538d36c8-1
- Auto-update to Monado commit 38d36c8

* Mon Aug 17 2026 GitHub Actions <actions@github.com> - 2026081701072f194e3-1
- Auto-update to Monado commit 2f194e3

* Fri Aug 14 2026 GitHub Actions <actions@github.com> - 2026081401458a62c1d-1
- Auto-update to Monado commit 8a62c1d

* Tue Aug 11 2026 GitHub Actions <actions@github.com> - 2026081101277c2b8f8-1
- Auto-update to Monado commit 7c2b8f8

* Wed Aug 05 2026 GitHub Actions <actions@github.com> - 202608050220735e29e-1
- Auto-update to Monado commit 735e29e

* Mon Aug 03 2026 GitHub Actions <actions@github.com> - 202608030236826fb91-1
- Auto-update to Monado commit 826fb91

* Sun Aug 02 2026 GitHub Actions <actions@github.com> - 202608020234db2786b-1
- Auto-update to Monado commit db2786b

* Sat Aug 01 2026 GitHub Actions <actions@github.com> - 2026080102355c93999-1
- Auto-update to Monado commit 5c93999

* Thu Jul 30 2026 GitHub Actions <actions@github.com> - 20260730021024e2c42-1
- Auto-update to Monado commit 24e2c42

* Tue Jul 28 2026 GitHub Actions <actions@github.com> - 202607280223945820b-1
- Auto-update to Monado commit 945820b

* Mon Jul 27 2026 GitHub Actions <actions@github.com> - 20260727024205bbdab-1
- Auto-update to Monado commit 05bbdab

* Sun Jul 26 2026 GitHub Actions <actions@github.com> - 2026072602342a5f8f4-1
- Auto-update to Monado commit 2a5f8f4

* Sat Jul 25 2026 GitHub Actions <actions@github.com> - 2026072502281622ff0-1
- Auto-update to Monado commit 1622ff0

* Thu Jul 23 2026 GitHub Actions <actions@github.com> - 202607230232983a8a5-1
- Auto-update to Monado commit 983a8a5

* Wed Jul 22 2026 GitHub Actions <actions@github.com> - 202607220228640ec34-1
- Auto-update to Monado commit 640ec34

* Sat Jul 18 2026 GitHub Actions <actions@github.com> - 2026071802131c5fbbd-1
- Auto-update to Monado commit 1c5fbbd

* Thu Jul 16 2026 GitHub Actions <actions@github.com> - 202607160225a0c57c0-1
- Auto-update to Monado commit a0c57c0

* Wed Jul 15 2026 GitHub Actions <actions@github.com> - 2026071502122e7d9ea-1
- Auto-update to Monado commit 2e7d9ea

* Tue Jul 14 2026 GitHub Actions <actions@github.com> - 202607140220f3c58ac-1
- Auto-update to Monado commit f3c58ac

* Sun Jul 12 2026 GitHub Actions <actions@github.com> - 2026071202348760186-1
- Auto-update to Monado commit 8760186

* Sat Jul 11 2026 GitHub Actions <actions@github.com> - 202607110228c0bbc02-1
- Auto-update to Monado commit c0bbc02

* Fri Jul 10 2026 GitHub Actions <actions@github.com> - 2026071002508eb0512-1
- Auto-update to Monado commit 8eb0512

* Thu Jul 09 2026 GitHub Actions <actions@github.com> - 20260709024834acf52-1
- Auto-update to Monado commit 34acf52

* Mon Jul 06 2026 GitHub Actions <actions@github.com> - 20260706032098cdbe6-1
- Auto-update to Monado commit 98cdbe6

* Sun Jul 05 2026 GitHub Actions <actions@github.com> - 2026070502534b339a2-1
- Auto-update to Monado commit 4b339a2

* Fri Jul 03 2026 GitHub Actions <actions@github.com> - 202607030247b9c5776-1
- Auto-update to Monado commit b9c5776

* Thu Jul 02 2026 GitHub Actions <actions@github.com> - 202607020324a5275d9-1
- Auto-update to Monado commit a5275d9

* Wed Jul 01 2026 GitHub Actions <actions@github.com> - 2026070103389dd9996-1
- Auto-update to Monado commit 9dd9996

* Tue Jun 30 2026 GitHub Actions <actions@github.com> - 202606300329aee891e-1
- Auto-update to Monado commit aee891e

* Mon Jun 29 2026 GitHub Actions <actions@github.com> - 20260629034107e328a-1
- Auto-update to Monado commit 07e328a

* Sun Jun 28 2026 GitHub Actions <actions@github.com> - 2026062803377c751d4-1
- Auto-update to Monado commit 7c751d4

* Sat Jun 27 2026 GitHub Actions <actions@github.com> - 2026062702547dbd760-1
- Auto-update to Monado commit 7dbd760

* Fri Jun 26 2026 GitHub Actions <actions@github.com> - 202606260331caa25ab-1
- Auto-update to Monado commit caa25ab

* Thu Jun 25 2026 GitHub Actions <actions@github.com> - 20260625032311a8535-1
- Auto-update to Monado commit 11a8535

* Wed Jun 24 2026 GitHub Actions <actions@github.com> - 202606240325c9ae292-1
- Auto-update to Monado commit c9ae292

* Tue Jun 23 2026 GitHub Actions <actions@github.com> - 2026062303239850c5c-1
- Auto-update to Monado commit 9850c5c

* Sat Jun 20 2026 GitHub Actions <actions@github.com> - 2026062003347363fee-1
- Auto-update to Monado commit 7363fee

* Fri Jun 19 2026 GitHub Actions <actions@github.com> - 2026061904077a01725-1
- Auto-update to Monado commit 7a01725

* Thu Jun 18 2026 GitHub Actions <actions@github.com> - 2026061803432c3672c-1
- Auto-update to Monado commit 2c3672c

* Tue Jun 16 2026 GitHub Actions <actions@github.com> - 202606160355e89290d-1
- Auto-update to Monado commit e89290d

* Mon Jun 15 2026 GitHub Actions <actions@github.com> - 202606150405d1ad511-1
- Auto-update to Monado commit d1ad511

* Sun Jun 14 2026 GitHub Actions <actions@github.com> - 2026061403540a4d733-1
- Auto-update to Monado commit 0a4d733

* Tue Jun 09 2026 GitHub Actions <actions@github.com> - 2026060902556c98049-1
- Auto-update to Monado commit 6c98049

* Sat Jun 06 2026 GitHub Actions <actions@github.com> - 2026060602565941da7-1
- Auto-update to Monado commit 5941da7

* Fri Jun 05 2026 GitHub Actions <actions@github.com> - 2026060503354ac3dbd-1
- Auto-update to Monado commit 4ac3dbd

* Wed Jun 03 2026 GitHub Actions <actions@github.com> - 202606030355f1d2aff-1
- Auto-update to Monado commit f1d2aff

* Tue Jun 02 2026 GitHub Actions <actions@github.com> - 202606020345ebc3f65-1
- Auto-update to Monado commit ebc3f65

* Mon Jun 01 2026 GitHub Actions <actions@github.com> - 20260601035384b14a4-1
- Auto-update to Monado commit 84b14a4

* Sat May 30 2026 GitHub Actions <actions@github.com> - 202605300253f651951-1
- Auto-update to Monado commit f651951

* Thu May 28 2026 GitHub Actions <actions@github.com> - 202605280256f1a30a6-1
- Auto-update to Monado commit f1a30a6

* Wed May 27 2026 GitHub Actions <actions@github.com> - 2026052703372140619-1
- Auto-update to Monado commit 2140619

* Sat May 23 2026 GitHub Actions <actions@github.com> - 20260523024960f1b6c-1
- Auto-update to Monado commit 60f1b6c

* Thu May 14 2026 GitHub Actions <actions@github.com> - 202605140256d0e85c8-1
- Auto-update to Monado commit d0e85c8

* Wed May 13 2026 GitHub Actions <actions@github.com> - 202605130253a971bcf-1
- Auto-update to Monado commit a971bcf

* Mon May 11 2026 GitHub Actions <actions@github.com> - 20260511025681e02d3-1
- Auto-update to Monado commit 81e02d3

* Sat May 09 2026 GitHub Actions <actions@github.com> - 2026050902419e968d4-1
- Auto-update to Monado commit 9e968d4

* Fri May 08 2026 GitHub Actions <actions@github.com> - 2026050802464781e79-1
- Auto-update to Monado commit 4781e79

* Thu May 07 2026 GitHub Actions <actions@github.com> - 2026050702420db1d91-1
- Auto-update to Monado commit 0db1d91

* Wed May 06 2026 GitHub Actions <actions@github.com> - 2026050602406c6fab4-1
- Auto-update to Monado commit 6c6fab4

* Tue May 05 2026 GitHub Actions <actions@github.com> - 202605050236b7d542b-1
- Auto-update to Monado commit b7d542b

* Sat May 02 2026 GitHub Actions <actions@github.com> - 202605020234fea2ceb-1
- Auto-update to Monado commit fea2ceb

* Fri May 01 2026 GitHub Actions <actions@github.com> - 2026050102520b0bb1b-1
- Auto-update to Monado commit 0b0bb1b

* Thu Apr 30 2026 GitHub Actions <actions@github.com> - 2026043002451adfc88-1
- Auto-update to Monado commit 1adfc88

* Wed Apr 29 2026 GitHub Actions <actions@github.com> - 2026042902446cd7ff8-1
- Auto-update to Monado commit 6cd7ff8

* Tue Apr 28 2026 GitHub Actions <actions@github.com> - 2026042802455f5b2b4-1
- Auto-update to Monado commit 5f5b2b4

* Mon Apr 27 2026 GitHub Actions <actions@github.com> - 2026042702371dc96c2-1
- Auto-update to Monado commit 1dc96c2

* Thu Apr 23 2026 GitHub Actions <actions@github.com> - 202604230230628c83b-1
- Auto-update to Monado commit 628c83b

* Wed Apr 22 2026 GitHub Actions <actions@github.com> - 2026042202266578e7e-1
- Auto-update to Monado commit 6578e7e

* Fri Apr 17 2026 GitHub Actions <actions@github.com> - 202604170227c32301d-1
- Auto-update to Monado commit c32301d

* Wed Apr 15 2026 GitHub Actions <actions@github.com> - 202604150224a55b19d-1
- Auto-update to Monado commit a55b19d

* Sun Apr 12 2026 GitHub Actions <actions@github.com> - 202604120227287ec53-1
- Auto-update to Monado commit 287ec53

* Thu Apr 09 2026 GitHub Actions <actions@github.com> - 2026040902057f47872-1
- Auto-update to Monado commit 7f47872

* Wed Apr 08 2026 GitHub Actions <actions@github.com> - 2026040802124156456-1
- Auto-update to Monado commit 4156456

* Mon Apr 06 2026 GitHub Actions <actions@github.com> - 202604060224f4dc0ec-1
- Auto-update to Monado commit f4dc0ec

* Sat Apr 04 2026 GitHub Actions <actions@github.com> - 202604040201824ff0d-1
- Auto-update to Monado commit 824ff0d

* Fri Apr 03 2026 GitHub Actions <actions@github.com> - 2026040302087180322-1
- Auto-update to Monado commit 7180322

* Thu Apr 02 2026 GitHub Actions <actions@github.com> - 20260402020727d3634-1
- Auto-update to Monado commit 27d3634

* Wed Apr 01 2026 GitHub Actions <actions@github.com> - 202604010228ac3f23f-1
- Auto-update to Monado commit ac3f23f

* Fri Mar 27 2026 GitHub Actions <actions@github.com> - 202603270210d5fa9af-1
- Auto-update to Monado commit d5fa9af

* Wed Mar 25 2026 GitHub Actions <actions@github.com> - 202603250203a4f8d78-1
- Auto-update to Monado commit a4f8d78

* Tue Mar 24 2026 GitHub Actions <actions@github.com> - 20260324015800ac280-1
- Auto-update to Monado commit 00ac280

* Sat Mar 21 2026 GitHub Actions <actions@github.com> - 202603210152ef152c9-1
- Auto-update to Monado commit ef152c9

* Wed Mar 18 2026 GitHub Actions <actions@github.com> - 2026031802047ff112f-1
- Auto-update to Monado commit 7ff112f

* Tue Mar 17 2026 GitHub Actions <actions@github.com> - 2026031701598b4dbf5-1
- Auto-update to Monado commit 8b4dbf5

* Fri Mar 13 2026 GitHub Actions <actions@github.com> - 202603130156aa8908d-1
- Auto-update to Monado commit aa8908d

* Thu Mar 12 2026 GitHub Actions <actions@github.com> - 202603120159238efdc-1
- Auto-update to Monado commit 238efdc

* Wed Mar 11 2026 GitHub Actions <actions@github.com> - 2026031101538ff0ba3-1
- Auto-update to Monado commit 8ff0ba3

* Tue Mar 10 2026 GitHub Actions <actions@github.com> - 20260310015316a030f-1
- Auto-update to Monado commit 16a030f

* Sat Mar 07 2026 GitHub Actions <actions@github.com> - 2026030701505976596-1
- Auto-update to Monado commit 5976596

* Fri Mar 06 2026 GitHub Actions <actions@github.com> - 202603060158945807f-1
- Auto-update to Monado commit 945807f

* Thu Mar 05 2026 GitHub Actions <actions@github.com> - 20260305015801d02d5-1
- Auto-update to Monado commit 01d02d5

* Tue Mar 03 2026 GitHub Actions <actions@github.com> - 202603030201b59c002-1
- Auto-update to Monado commit b59c002

* Thu Feb 26 2026 GitHub Actions <actions@github.com> - 202602260156a357444-1
- Auto-update to Monado commit a357444

* Wed Feb 25 2026 GitHub Actions <actions@github.com> - 20260225020144c36d8-1
- Auto-update to Monado commit 44c36d8

* Tue Feb 24 2026 GitHub Actions <actions@github.com> - 2026022401583c18853-1
- Auto-update to Monado commit 3c18853

* Fri Feb 20 2026 GitHub Actions <actions@github.com> - 202602200157c2ddab5-1
- Auto-update to Monado commit c2ddab5

* Thu Feb 19 2026 GitHub Actions <actions@github.com> - 202602190201ee655a9-1
- Auto-update to Monado commit ee655a9

* Wed Feb 18 2026 GitHub Actions <actions@github.com> - 202602180203c775ddd-1
- Auto-update to Monado commit c775ddd

* Tue Feb 17 2026 GitHub Actions <actions@github.com> - 202602170159c11afa5-1
- Auto-update to Monado commit c11afa5

* Sun Feb 15 2026 GitHub Actions <actions@github.com> - 202602150205bfdfdb7-1
- Auto-update to Monado commit bfdfdb7

* Sat Feb 14 2026 GitHub Actions <actions@github.com> - 20260214015509aa619-1
- Auto-update to Monado commit 09aa619

* Fri Feb 13 2026 GitHub Actions <actions@github.com> - 2026021302066b0e2ce-1
- Auto-update to Monado commit 6b0e2ce

* Tue Feb 10 2026 GitHub Actions <actions@github.com> - 2026021002137aa33fc-1
- Auto-update to Monado commit 7aa33fc

* Sun Feb 08 2026 GitHub Actions <actions@github.com> - 2026020802268b46a39-1
- Auto-update to Monado commit 8b46a39

* Sat Feb 07 2026 GitHub Actions <actions@github.com> - 20260207015381b7247-1
- Auto-update to Monado commit 81b7247

* Fri Feb 06 2026 GitHub Actions <actions@github.com> - 202602060156756e5fd-1
- Auto-update to Monado commit 756e5fd

* Thu Feb 05 2026 GitHub Actions <actions@github.com> - 2026020501570877fc2-1
- Auto-update to Monado commit 0877fc2

* Wed Feb 04 2026 GitHub Actions <actions@github.com> - 202602040155457302b-1
- Auto-update to Monado commit 457302b

* Tue Feb 03 2026 GitHub Actions <actions@github.com> - 202602030200cc967a2-1
- Auto-update to Monado commit cc967a2

* Sun Feb 01 2026 GitHub Actions <actions@github.com> - 202602010210c399c3a-1
- Auto-update to Monado commit c399c3a

* Sat Jan 31 2026 GitHub Actions <actions@github.com> - 2026013101500ff2924-1
- Auto-update to Monado commit 0ff2924

* Fri Jan 30 2026 GitHub Actions <actions@github.com> - 20260130015416f43e9-1
- Auto-update to Monado commit 16f43e9

* Thu Jan 29 2026 GitHub Actions <actions@github.com> - 20260129015404adeee-1
- Auto-update to Monado commit 04adeee

* Wed Jan 28 2026 GitHub Actions <actions@github.com> - 2026012801420b5795b-1
- Auto-update to Monado commit 0b5795b

* Tue Jan 27 2026 GitHub Actions <actions@github.com> - 20260127014550d59a5-1
- Auto-update to Monado commit 50d59a5

* Sat Jan 24 2026 GitHub Actions <actions@github.com> - 2026012401286d58eab-1
- Auto-update to Monado commit 6d58eab

* Fri Jan 23 2026 GitHub Actions <actions@github.com> - 202601230139793ae04-1
- Auto-update to Monado commit 793ae04

* Thu Jan 22 2026 GitHub Actions <actions@github.com> - 20260122014249e069a-1
- Auto-update to Monado commit 49e069a

* Wed Jan 21 2026 GitHub Actions <actions@github.com> - 2026012101425b97d91-1
- Auto-update to Monado commit 5b97d91

* Sun Jan 18 2026 GitHub Actions <actions@github.com> - 202601180146fa2f9f5-1
- Auto-update to Monado commit fa2f9f5

* Sat Jan 17 2026 GitHub Actions <actions@github.com> - 202601170126be0b641-1
- Auto-update to Monado commit be0b641

* Fri Jan 16 2026 GitHub Actions <actions@github.com> - 202601160140edecfb2-1
- Auto-update to Monado commit edecfb2

* Wed Jan 14 2026 GitHub Actions <actions@github.com> - 2026011401425029446-1
- Auto-update to Monado commit 5029446

* Tue Jan 13 2026 GitHub Actions <actions@github.com> - 20260113012693d5848-1
- Auto-update to Monado commit 93d5848

* Fri Jan 09 2026 GitHub Actions <actions@github.com> - 202601090139a40b4d2-1
- Auto-update to Monado commit a40b4d2

* Sat Jan 03 2026 GitHub Actions <actions@github.com> - 202601030124b58d31a-1
- Auto-update to Monado commit b58d31a

* Fri Jan 02 2026 GitHub Actions <actions@github.com> - 2026010201391b0d1b1-1
- Auto-update to Monado commit 1b0d1b1

* Wed Dec 31 2025 GitHub Actions <actions@github.com> - 202512310128072cdeb-1
- Auto-update to Monado commit 072cdeb

* Tue Dec 30 2025 GitHub Actions <actions@github.com> - 2025123001270a61582-1
- Auto-update to Monado commit 0a61582

* Mon Dec 29 2025 GitHub Actions <actions@github.com> - 202512290144852aaa7-1
- Auto-update to Monado commit 852aaa7

* Sat Dec 27 2025 GitHub Actions <actions@github.com> - 202512270125e43dc19-1
- Auto-update to Monado commit e43dc19

* Sun Dec 21 2025 GitHub Actions <actions@github.com> - 2025122101410d39a0c-1
- Auto-update to Monado commit 0d39a0c

* Fri Dec 12 2025 GitHub Actions <actions@github.com> - 2025121201274e5de8d-1
- Auto-update to Monado commit 4e5de8d

* Thu Dec 11 2025 GitHub Actions <actions@github.com> - 202512110127651a749-1
- Auto-update to Monado commit 651a749

* Wed Dec 10 2025 GitHub Actions <actions@github.com> - 202512100126bbe8c07-1
- Auto-update to Monado commit bbe8c07

* Tue Dec 09 2025 GitHub Actions <actions@github.com> - 202512090125908ed93-1
- Auto-update to Monado commit 908ed93

* Mon Dec 08 2025 GitHub Actions <actions@github.com> - 202512080125bd150b7-1
- Auto-update to Monado commit bd150b7

* Sat Dec 06 2025 GitHub Actions <actions@github.com> - 2025120601210660170-1
- Auto-update to Monado commit 0660170

* Fri Dec 05 2025 GitHub Actions <actions@github.com> - 202512050125f24ee92-1
- Auto-update to Monado commit f24ee92

* Thu Dec 04 2025 GitHub Actions <actions@github.com> - 2025120401249cff76f-1
- Auto-update to Monado commit 9cff76f

* Wed Dec 03 2025 GitHub Actions <actions@github.com> - 2025120301243180b3c-1
- Auto-update to Monado commit 3180b3c

* Tue Dec 02 2025 GitHub Actions <actions@github.com> - 202512020124c62c727-1
- Auto-update to Monado commit c62c727

* Mon Dec 01 2025 GitHub Actions <actions@github.com> - 2025120101472ebbca8-1
- Auto-update to Monado commit 2ebbca8

* Sun Nov 30 2025 GitHub Actions <actions@github.com> - 202511300140c597b20-1
- Auto-update to Monado commit c597b20

* Sat Nov 29 2025 GitHub Actions <actions@github.com> - 20251129012149fb440-1
- Auto-update to Monado commit 49fb440

* Fri Nov 28 2025 GitHub Actions <actions@github.com> - 20251128012135ed3c9-1
- Auto-update to Monado commit 35ed3c9

* Thu Nov 27 2025 GitHub Actions <actions@github.com> - 202511270121962a286-1
- Auto-update to Monado commit 962a286

* Wed Nov 26 2025 GitHub Actions <actions@github.com> - 20251126012300e8419-1
- Auto-update to Monado commit 00e8419

* Mon Nov 24 2025 GitHub Actions <actions@github.com> - 2025112401278fbc390-1
- Auto-update to Monado commit 8fbc390

* Sat Nov 22 2025 GitHub Actions <actions@github.com> - 202511220119a5d8548-1
- Auto-update to Monado commit a5d8548

* Fri Nov 21 2025 GitHub Actions <actions@github.com> - 2025112101212f0d747-1
- Auto-update to Monado commit 2f0d747

* Thu Nov 20 2025 GitHub Actions <actions@github.com> - 202511200121822e93d-1
- Auto-update to Monado commit 822e93d

* Wed Nov 19 2025 GitHub Actions <actions@github.com> - 20251119012361d59ca-1
- Auto-update to Monado commit 61d59ca

* Tue Nov 18 2025 GitHub Actions <actions@github.com> - 2025111801226ddfc57-1
- Auto-update to Monado commit 6ddfc57

* Mon Nov 17 2025 GitHub Actions <actions@github.com> - 2025111701239e61ac2-1
- Auto-update to Monado commit 9e61ac2

* Sat Nov 15 2025 GitHub Actions <actions@github.com> - 2025111501207d5fa81-1
- Auto-update to Monado commit 7d5fa81

* Fri Nov 14 2025 GitHub Actions <actions@github.com> - 202511140123ac54132-1
- Auto-update to Monado commit ac54132

* Thu Nov 13 2025 GitHub Actions <actions@github.com> - 202511130123b8916b8-1
- Auto-update to Monado commit b8916b8

* Wed Nov 12 2025 GitHub Actions <actions@github.com> - 20251112012219335a8-1
- Auto-update to Monado commit 19335a8

* Tue Nov 11 2025 GitHub Actions <actions@github.com> - 202511110123719bcd4-1
- Auto-update to Monado commit 719bcd4

* Sat Nov 08 2025 GitHub Actions <actions@github.com> - 2025110801183704210-1
- Auto-update to Monado commit 3704210

* Fri Nov 07 2025 GitHub Actions <actions@github.com> - 2025110701227039af8-1
- Auto-update to Monado commit 7039af8

* Thu Nov 06 2025 GitHub Actions <actions@github.com> - 202511060122ddb446f-1
- Auto-update to Monado commit ddb446f

* Sat Nov 01 2025 GitHub Actions <actions@github.com> - 20251101012535348e6-1
- Auto-update to Monado commit 35348e6

* Thu Oct 30 2025 GitHub Actions <actions@github.com> - 202510300123e8eb2ed-1
- Auto-update to Monado commit e8eb2ed

* Wed Oct 29 2025 GitHub Actions <actions@github.com> - 20251029012471b786a-1
- Auto-update to Monado commit 71b786a

* Tue Oct 28 2025 GitHub Actions <actions@github.com> - 20251028011857a9631-1
- Auto-update to Monado commit 57a9631

* Fri Oct 24 2025 GitHub Actions <actions@github.com> - 20251024011644aecfc-1
- Auto-update to Monado commit 44aecfc

* Wed Oct 22 2025 GitHub Actions <actions@github.com> - 2025102201222f95723-1
- Auto-update to Monado commit 2f95723

* Sun Oct 19 2025 GitHub Actions <actions@github.com> - 2025101901274d64649-1
- Auto-update to Monado commit 4d64649

* Sat Oct 18 2025 GitHub Actions <actions@github.com> - 20251018011427d6760-1
- Auto-update to Monado commit 27d6760

* Thu Oct 09 2025 GitHub Actions <actions@github.com> - 202510090117bf6080c-1
- Auto-update to Monado commit bf6080c

* Tue Oct 07 2025 GitHub Actions <actions@github.com> - 20251007011606e62fc-1
- Auto-update to Monado commit 06e62fc

* Sat Oct 04 2025 GitHub Actions <actions@github.com> - 2025100401133c3587a-1
- Auto-update to Monado commit 3c3587a

* Fri Oct 03 2025 GitHub Actions <actions@github.com> - 202510030115a00c833-1
- Auto-update to Monado commit a00c833

* Thu Oct 02 2025 GitHub Actions <actions@github.com> - 20251002011568c3300-1
- Auto-update to Monado commit 68c3300

* Wed Oct 01 2025 GitHub Actions <actions@github.com> - 202510010125b129e4b-1
- Auto-update to Monado commit b129e4b

* Tue Sep 30 2025 GitHub Actions <actions@github.com> - 202509300118eaa3797-1
- Auto-update to Monado commit eaa3797

* Sun Sep 28 2025 GitHub Actions <actions@github.com> - 2025092801241cafc3a-1
- Auto-update to Monado commit 1cafc3a

* Sat Sep 27 2025 GitHub Actions <actions@github.com> - 2025092701147eb1ea9-1
- Auto-update to Monado commit 7eb1ea9

* Fri Sep 26 2025 GitHub Actions <actions@github.com> - 2025092601179952e77-1
- Auto-update to Monado commit 9952e77

* Thu Sep 25 2025 GitHub Actions <actions@github.com> - 20250925011710c5cdd-1
- Auto-update to Monado commit 10c5cdd

* Wed Sep 24 2025 GitHub Actions <actions@github.com> - 202509240116ba579e4-1
- Auto-update to Monado commit ba579e4

* Tue Sep 23 2025 GitHub Actions <actions@github.com> - 202509230116620f3c7-1
- Auto-update to Monado commit 620f3c7

* Tue Sep 16 2025 GitHub Actions <actions@github.com> - 2025091601158a31838-1
- Auto-update to Monado commit 8a31838

* Wed Sep 10 2025 GitHub Actions <actions@github.com> - 202509100115d575234-1
- Auto-update to Monado commit d575234

* Thu Sep 04 2025 GitHub Actions <actions@github.com> - 2025090401157905300-1
- Auto-update to Monado commit 7905300

* Sat Aug 30 2025 GitHub Actions <actions@github.com> - 20250830011452a2b84-1
- Auto-update to Monado commit 52a2b84

* Fri Aug 29 2025 GitHub Actions <actions@github.com> - 2025082901181244d50-1
- Auto-update to Monado commit 1244d50

* Thu Aug 28 2025 GitHub Actions <actions@github.com> - 202508280118e4931a4-1
- Auto-update to Monado commit e4931a4

* Wed Aug 27 2025 GitHub Actions <actions@github.com> - 2025082701182ed83e8-1
- Auto-update to Monado commit 2ed83e8

* Tue Aug 26 2025 GitHub Actions <actions@github.com> - 20250826012108ec900-1
- Auto-update to Monado commit 08ec900

* Thu Aug 21 2025 GitHub Actions <actions@github.com> - 20250821011976577fe-1
- Auto-update to Monado commit 76577fe

* Sat Aug 16 2025 GitHub Actions <actions@github.com> - 2025081601229abe461-1
- Auto-update to Monado commit 9abe461

* Fri Aug 15 2025 GitHub Actions <actions@github.com> - 2025081501268a823e8-1
- Auto-update to Monado commit 8a823e8

* Thu Aug 14 2025 GitHub Actions <actions@github.com> - 2025081401262bc8034-1
- Auto-update to Monado commit 2bc8034

* Sat Aug 09 2025 GitHub Actions <actions@github.com> - 2025080901256ba8ba8-1
- Auto-update to Monado commit 6ba8ba8

* Fri Aug 08 2025 GitHub Actions <actions@github.com> - 20250808014282706e4-1
- Auto-update to Monado commit 82706e4

* Thu Aug 07 2025 GitHub Actions <actions@github.com> - 2025080701425c137fe-1
- Auto-update to Monado commit 5c137fe

* Thu Jul 31 2025 GitHub Actions <actions@github.com> - 2025073101410d51322-1
- Auto-update to Monado commit 0d51322

* Tue Jul 29 2025 GitHub Actions <actions@github.com> - 202507290151c3717b0-1
- Auto-update to Monado commit c3717b0

* Thu Jul 24 2025 GitHub Actions <actions@github.com> - 20250724013971e3356-1
- Auto-update to Monado commit 71e3356

* Wed Jul 23 2025 GitHub Actions <actions@github.com> - 2025072301404f121e0-1
- Auto-update to Monado commit 4f121e0

* Tue Jul 22 2025 GitHub Actions <actions@github.com> - 202507220139c02a640-1
- Auto-update to Monado commit c02a640

* Fri Jul 18 2025 GitHub Actions <actions@github.com> - 202507181005723fa68-1
- Auto-update to Monado commit 723fa68

%autochangelog
