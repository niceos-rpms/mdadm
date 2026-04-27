Name:           mdadm
Version:        4.4
Release:        1%{?dist}
Summary:        A utility for managing and monitoring software RAID arrays
Summary(ru):    Утилита для управления и мониторинга программных RAID-массивов

License:        GPL-2.0-only
URL:            https://www.kernel.org/pub/linux/utils/raid/mdadm/
Source0:        https://www.kernel.org/pub/linux/utils/raid/mdadm/mdadm-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%description
mdadm is a tool for managing software RAID arrays on Linux. It can create,
assemble, monitor, and repair RAID arrays and supports multiple RAID levels such
as RAID 0, 1, 4, 5, 6, and 10. This package is required for administration and
monitoring of software RAID on the system.

%description -l ru
mdadm — инструмент для управления программными RAID-массивами в Linux. Он позволяет
создавать, собирать, отслеживать, обслуживать и восстанавливать RAID-массивы, а
также поддерживает различные уровни RAID (0, 1, 4, 5, 6, 10 и др.). Пакет необходим
для администрирования и мониторинга RAID на уровне операционной системы.

%prep
%autosetup

%build
%make_build

%install
make BINDIR=%{buildroot}/usr/sbin install

%files
%license COPYING
/usr/sbin/mdadm
/usr/sbin/mdmon

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 4.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
