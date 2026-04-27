Name:           docbook-utils
Version:        0.6.15
Release:        1%{?dist}
Summary:        DocBook document conversion and management utilities
Summary(ru):    Утилиты для преобразования и управления документами DocBook

License:        GPL-2.0-or-later
URL:            https://github.com/devexp-db/docbook-utils
Source0:        https://github.com/devexp-db/docbook-utils/releases/download/v%{version}/%{name}-%{version}.tar.xz
Source1:        db2html
Source2:        gdp-both.dsl
# RU: Поставляем более новую версию docbook2man-spec.pl для лучшей конвертации docbook2man (см. docbook2x).
# EN: Ship a newer docbook2man-spec.pl for improved docbook2man conversion (see docbook2x).
Source3:        docbook2man-spec.pl

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:       noarch

BuildRequires:  make
BuildRequires:  openjade
BuildRequires:  perl
BuildRequires:  perl-SGMLSpm
BuildRequires:  docbook-style-dsssl

Requires:       docbook-dtds
Requires:       docbook-style-dsssl >= 1.72
Requires:       perl-SGMLSpm >= 1.03ii
Requires:       gawk
Requires:       grep
Requires:       which
Requires:       text-www-browser

Suggests:       lynx

Obsoletes:      stylesheets < %{version}-%{release}
Provides:       stylesheets = %{version}-%{release}

%description
A set of utilities to work with DocBook documentation. It includes tools to
convert DocBook SGML/XML to various formats such as HTML, PDF and PostScript,
helping with publishing and managing DocBook-based documentation.

%description -l ru
Набор утилит для работы с документами в формате DocBook. Включает инструменты
для преобразования DocBook SGML/XML в различные форматы, такие как HTML, PDF и
PostScript, упрощая публикацию и сопровождение документации на DocBook.

%package        pdf
Summary:        Conversion of DocBook documents to PDF format
Summary(ru):    Преобразование документов DocBook в формат PDF
URL:            http://sources.redhat.com/docbook-tools/
License:        GPL-1.0-or-later

Requires:       docbook-utils = %{version}
Requires:       texlive-openvas-pdfdeps

Obsoletes:      stylesheets-db2pdf <= %{version}-%{release}
Provides:       stylesheets-db2pdf = %{version}-%{release}

%description -n %{name}-pdf
This subpackage contains utilities for converting DocBook documents to PDF,
allowing users to generate professionally formatted PDF output from DocBook
sources.

%description -l ru -n %{name}-pdf
Подпакет содержит утилиты для преобразования документов DocBook в формат PDF.
Эти инструменты позволяют создавать профессионально оформленные PDF-документы
из исходных файлов DocBook.

%prep
%setup -q

%build
./configure --prefix=%{_prefix} --mandir=%{_mandir} --libdir=%{_libdir}
%make_build

%install
DESTDIR=%{buildroot} make install prefix=%{_prefix} mandir=%{_mandir} docdir=/tmp

for util in dvi html pdf ps rtf; do
    ln -s docbook2$util %{buildroot}%{_bindir}/db2$util
    ln -s jw.1.gz %{buildroot}%{_mandir}/man1/db2$util.1
done

ln -s jw.1.gz %{buildroot}%{_mandir}/man1/docbook2txt.1

# RU: db2html не является просто симлинком, так как он создаёт выходной каталог.
# EN: db2html is not just a symlink, as it has to create the output directory.
rm -f %{buildroot}%{_bindir}/db2html
install -p -m 0755 %{SOURCE1} %{buildroot}%{_bindir}/db2html

install -p -m 0644 %{SOURCE2} %{buildroot}%{_datadir}/sgml/docbook/utils-%{version}/docbook-utils.dsl
install -p -m 0755 %{SOURCE3} %{buildroot}%{_datadir}/sgml/docbook/utils-%{version}/helpers/docbook2man-spec.pl

rm -rf %{buildroot}/tmp

%files
%license COPYING
%doc README TODO
%{_bindir}/jw
%{_bindir}/docbook2html
%{_bindir}/docbook2man
%{_bindir}/docbook2rtf
%{_bindir}/docbook2tex
%{_bindir}/docbook2texi
%{_bindir}/docbook2txt
%attr(0755,root,root) %{_bindir}/db2html
%{_bindir}/db2rtf
%{_bindir}/sgmldiff
%{_datadir}/sgml/docbook/utils-%{version}
%{_mandir}/*/db2dvi.*
%{_mandir}/*/db2html.*
%{_mandir}/*/db2ps.*
%{_mandir}/*/db2rtf.*
%{_mandir}/*/docbook2html.*
%{_mandir}/*/docbook2rtf.*
%{_mandir}/*/docbook2man.*
%{_mandir}/*/docbook2tex.*
%{_mandir}/*/docbook2texi.*
%{_mandir}/*/docbook2txt.*
%{_mandir}/*/jw.*
%{_mandir}/*/sgmldiff.*
%{_mandir}/*/*-spec.*

%files pdf
%{_bindir}/docbook2pdf
%{_bindir}/docbook2dvi
%{_bindir}/docbook2ps
%{_bindir}/db2dvi
%{_bindir}/db2pdf
%{_bindir}/db2ps
%{_mandir}/*/db2pdf.*
%{_mandir}/*/docbook2pdf.*
%{_mandir}/*/docbook2dvi.*
%{_mandir}/*/docbook2ps.*

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 0.6.15-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
