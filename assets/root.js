'use strict';
let language;
try { language = localStorage.getItem('kaojiten-language'); } catch (_) {}
if (!['en', 'ja'].includes(language)) {
  language = (navigator.languages || [navigator.language]).find(l => /^(ja|en)(-|$)/i.test(l)) || 'en';
  language = /^ja/i.test(language) ? 'ja' : 'en';
}
const link = document.querySelector('a[lang="' + language + '"]');
location.replace(link.href);
