Name:           python3-charset-normalizer
Version:        3.3.2
Release:        1%{?dist}
Summary:        The Real First Universal Charset Detector (Python)
Summary(ru):    Обнаружение и нормализация кодировок текста для Python

License:        MIT
URL:            https://github.com/ousret/charset_normalizer
Source0:        https://files.pythonhosted.org/packages/source/c/charset-normalizer/charset-normalizer-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

Requires:       python3-setuptools

%description
charset-normalizer is a Python library for detecting the character encoding of
text and normalizing it to a consistent Unicode representation. It is useful
when processing data with unknown or mixed encodings.

%description -l ru
charset-normalizer — библиотека Python для определения кодировки текста и
приведения его к единообразному представлению в Unicode. Полезна при обработке
данных с неизвестной или смешанной кодировкой.

%prep
%autosetup -p1 -n charset-normalizer-%{version}

# RU: Удаляем настройки pytest-cov из setup.cfg (как в исходнике).
# EN: Remove pytest-cov settings from setup.cfg (kept as in the original).
sed -i "/addopts = --cov/d" setup.cfg

%build
%py3_build

%install
%py3_install
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%files
%{_bindir}/normalizer
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 3.3.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
