%global tl_name lua-unicode-math
%global tl_revision 79839

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.10
Release:	%{tl_revision}.1
Summary:	OpenType Math font support for LuaLaTeX
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/lua-unicode-math
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/lua-unicode-math.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/lua-unicode-math.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/lua-unicode-math.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
A faster and more compatible package to support using OpenType math
fonts in LuaLaTeX as an alternative for unicode-math.

