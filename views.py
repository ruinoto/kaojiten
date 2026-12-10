"""Single-page dictionary views generated from shared entries and examples."""
import html,unicodedata
import vocabulary as japanese_vocabulary
from collections import defaultdict
from reference import sense_url
E=lambda value:html.escape(str(value),quote=True).replace('&#x27;',"'")

def render(lang,ui,tags,families,examples,performances):
 other='ja' if lang=='en' else 'en';t=lambda k:E(ui[k][lang])
 def pair(v,tag='span',cls='pair'):
  return f'<{tag} class="{cls}"><span lang="{lang}" class="primary">{E(v[lang])}</span><span lang="{other}" class="secondary">{E(v[other])}</span></{tag}>'
 entries={e['id']:e for f in families for e in f['entry']}
 def evidence(item):
  text=f'<div class="evidence"><a href="{E(item["url"])}">{pair(item["source_title"])}</a><time>{E(item["date"])}</time>{pair(item["paraphrase"],"p")}'
  if 'survey' in item:
   s=item['survey'];text+=f'<dl><dt>{t("method")}</dt><dd>{pair(s["method"])}</dd><dt>{t("population")}</dt><dd>{pair(s["population"])}</dd><dt>{t("period")}</dt><dd>{s["start_date"]} – {s["end_date"]}</dd><dt>{t("responses")}</dt><dd>{s["responses"]:,}</dd></dl>'
  return text+'</div>'
 def overlay(e):
  if 'performance' not in e:return ''
  animations={}
  for step in performances[e['performance']]['steps']:
   begin='indefinite'
   if 'begin' in step:
    part,offset=step['begin'].split('+');begin=e['id']+'-'+part+'.begin+'+offset
   attrs=f'id="{e["id"]}-{step["part"]}" begin="{begin}" dur="{step["dur"]}" values="{step["values"]}" fill="remove"'
   if 'key_times' in step:attrs+=f' keyTimes="{step["key_times"]}"'
   animations[step['part']]=f'<animateTransform attributeName="transform" type="translate" {attrs}/>' if step['animate']=='translate' else f'<animate attributeName="opacity" {attrs}/>'
  return '<svg class="performance" aria-hidden="true" lang="ja">'+''.join(f'<text data-part="{p}" xml:space="preserve" dominant-baseline="text-before-edge">{E(v)}{animations.get(p,"")}</text>' for p,v in e['parts'].items())+'</svg>'
 def copy(e):return f'<button type="button" class="copy" data-copy="{e["id"]}" aria-label="{t("copy")}: {E(e["name"][lang])}"><span class="status" aria-live="polite">{t("copy")}</span></button>'
 def specimen(e):
  return f'<span class="specimen" lang="ja" dir="ltr" role="img" aria-label="{E(e["name"][lang])}"><span class="prefix" data-part="prefix">{E(e["prefix"])}</span><bdi class="base" dir="ltr"><span data-part="face">{E(e["parts"]["face"])}</span><span data-part="arm">{E(e["parts"]["arm"])}</span></bdi><span class="suffix" data-part="suffix">{E(e["suffix"])}</span></span>'
 def row(e):
  taglinks=''.join(f'<button class="tag" data-facet="{group}" data-value="{e[group]}">{E(tags[group][e[group]][lang])}</button>' for group in ('gesture','effect'))
  taglinks+=f'<button class="tag" data-facet="provenance" data-value="{e["provenance"]["kind"]}">{t(e["provenance"]["kind"])}</button>'
  summary=f'<summary><span class="face-cell">{specimen(e)}{overlay(e)}<small class="codepoints">{E(e["codepoints"])}</small></span>{pair(e["name"],cls="pair entry-name")}<span class="tags">{taglinks}</span>{copy(e)}</summary>'
  detail=f'<div class="entry-detail">{pair(e["usage"],"p")}<h3>{t("provenance")} · {t(e["provenance"]["kind"])}</h3>{pair(e["provenance"]["note"],"p")}'
  if e['provenance'].get('source') not in ('','unknown','in widespread use; origin unknown'):detail+=f'<p>{E(e["provenance"]["source"])}</p>'
  if 'performance' in e:detail+=f'<button class="play" data-play="{e["id"]}" hidden>{t("play")} · {E(performances[e["performance"]]["name"][lang])}</button>'
  for sense in e.get('sense',[]):
   detail+=f'<section class="sense" id="{e["id"]}--{sense["id"]}"><h3>{pair(sense["gloss"])}</h3>{pair(sense["note"],"p")}'
   if 'standing' in sense:
    detail+=f'<p class="sense-standing" data-standing="{E(sense["standing"])}">{pair(ui[sense["standing"]])}</p>'
    source=sense['provenance']
    detail+=f'<p class="sense-source"><a href="{E(source["locator"])}">{pair(source["source"])}</a></p>'
   for field in ('persona','expected_reply'):
    if field in sense:detail+=f'<p><strong>{t(field)}</strong> {pair(sense[field])}</p>'
   if 'construction' in sense:
    detail+=f'<dl class="construction"><dt>{t("position")}</dt><dd>{pair(sense["construction"]["position"])}</dd><dt>{t("accompanying_words")}</dt><dd>{pair(sense["construction"]["words"])}</dd></dl>'
   if sense.get('turn'):
    detail+=f'<h4>{t("reply_ritual")}</h4><ol class="reply-turns">'
    for turn in sense['turn']:
     detail+=f'<li data-speaker="{E(turn["speaker"])}"><strong>{t("speaker")} {E(turn["speaker"])}</strong> <bdi dir="ltr" lang="ja">{E(turn["text"])}</bdi>{pair(turn["translation"],"p")}</li>'
    detail+='</ol>'
   for field in ('age','era','community'):
    if field in sense:detail+=pair(sense[field],'p')
   for claim in sense.get('claim',[]):
    detail+=f'<article class="claim" data-claim="{claim["id"]}">{pair(claim["text"],"p")}<p>{pair(claim["attribution"])}</p>'+''.join(evidence(item) for item in claim['evidence'])+'</article>'
   for ex in examples:
    if any(r['entry']==e['id'] and r['sense']==sense['id'] for r in ex['row']):detail+=f'<a class="example-backlink" href="#{ex["id"]}">{pair(ex["name"])}</a>'
   detail+='</section>'
  anatomy=''
  for c in e['glyph']:
   flag='combining' if unicodedata.category(c).startswith('M') else 'waw' if c=='و' else None
   anatomy+=f'<tr><td>U+{ord(c):04X}</td><td>{E(unicodedata.name(c,"UNNAMED"))}</td><td>{unicodedata.category(c)}</td><td>{t(flag) if flag else "—"}</td></tr>'
  detail+=f'<h3>{t("details")}</h3><table class="anatomy"><thead><tr>'+''.join(f'<th scope="col">{t(k)}</th>' for k in ('codepoint','unicode','category','flag'))+'</tr></thead><tbody>'+anatomy+'</tbody></table></div>'
  return f'<details class="entry" data-id="{e["id"]}" id="{e["id"]}">{summary}{detail}<template class="exact">{E(e["glyph"])}</template></details>'
 out=f'<form class="filters" role="search"><label class="search">{t("search")}<input name="q" type="search" autocomplete="off" aria-keyshortcuts="/"></label>'
 for group in ('gesture','effect','intensity','provenance'):
  vocabulary=tags[group] if group!='provenance' else {k:ui[k] for k in ('original','adaptation','sourced')}
  out+=f'<label>{t(group)}<select name="{group}"><option value="">{t("all")}</option>'+''.join(f'<option value="{k}" data-label="{E(v[lang])}">{E(v[lang])}</option>' for k,v in vocabulary.items())+'</select></label>'
 out+=f'<button type="reset">{t("reset")}</button><button type="button" data-view="matrix" aria-pressed="false">{t("matrix")}</button><button type="button" data-fold aria-pressed="false">{t("fold_families")}</button><output class="result-count" aria-live="polite"></output></form><p class="empty" hidden>{t("empty")}</p><noscript>{t("noscript")}</noscript><div class="dictionary">'
 for f in families:
  # Family and entry anchors are distinct even when their machine ids coincide.
  family_anchor=f['id'] if f['id'] not in entries else 'family-'+f['id']
  out+=f'<section class="family-section" id="{family_anchor}"><h2>{pair(f["short"])}<span class="family-count">{len(f["entry"])}</span></h2>'
  out+='<div class="variant-chips" role="group" aria-label="'+t('entry')+'">'+''.join(f'<button type="button" data-variant="{e["id"]}" aria-controls="{e["id"]}" aria-pressed="false" title="{E(e["name"][lang])} · {E(e["name"][other])}" aria-label="{E(e["name"][lang])} · {E(e["name"][other])}">{i}</button>' for i,e in enumerate(f['entry'],1))+'</div>'
  levels=sorted({e.get('intensity',-1) for e in f['entry']});effects=list(dict.fromkeys(e['effect'] for e in f['entry']))
  out+=f'<div class="entries" style="--levels:{len(levels)}">'
  for i,level in enumerate(levels,2):out+=f'<div class="matrix-axis" style="--r:1;--c:{i}">{E(tags["intensity"][str(level)][lang]) if level>=0 else "—"}</div>'
  for i,effect in enumerate(effects,2):out+=f'<div class="matrix-axis" style="--r:{i};--c:1">{E(tags["effect"][effect][lang])}</div>'
  cells=defaultdict(list)
  for e in f['entry']:cells[(e['effect'],e.get('intensity',-1))].append(e)
  for (effect,level),group in cells.items():
   out+=f'<div class="matrix-cell" style="--r:{effects.index(effect)+2};--c:{levels.index(level)+2}" data-effect="{effect}" data-intensity="{level}"><span class="cell-label">{E(tags["effect"][effect][lang])} · {E(tags["intensity"][str(level)][lang]) if level>=0 else "—"}</span>'+''.join(row(e) for e in group)+'</div>'
  out+='</div></section>'
 out+='</div>'
 out+=f'<details class="vocabulary" id="japanese-words"><summary>{pair(ui["vocabulary"])}</summary><p>{pair(ui["vocabulary_note"])}</p><div class="vocabulary-terms">'
 for term in japanese_vocabulary.load(list(entries.values())):
  out+=f'<button type="button" class="vocabulary-term" data-term="{term["id"]}" data-entries="{" ".join(term["entries"])}" aria-pressed="false"><strong lang="ja">{E(term["word"])}</strong><span lang="ja">{E(term["kana"])}</span><span lang="en">{E(term["romanisation"])}</span>{pair(term["gloss"])}<span class="term-count">{len(term["entries"])}</span></button>'
 out+='</div></details><section class="examples"><h2>'+t('examples')+'</h2>'
 for ex in examples:
  out+=f'<section class="example" id="{ex["id"]}"><h3>{pair(ex["name"])}</h3><p class="example-kind">{pair(ui[ex["kind"]])}</p>'
  if ex['kind']=='constructed':out+=pair(ui['constructed_note'],'p')
  out+=pair(ex['translation'],'p')
  for r in ex['row']:
   e=entries[r['entry']]
   out+=f'<div class="example-row" data-example-entry="{e["id"]}"><bdi class="sentence-face" dir="ltr" lang="ja"><span class="sentence">{E(ex["sentence"][lang]+ex["separator"])}</span><span class="example-face specimen-inline" role="img" aria-label="{E(e["name"][lang])}">{E(e["glyph"])}</span></bdi><a class="reading" href="{sense_url(lang,e["id"],r["sense"])}">{pair(r["reading"])}</a>{copy(e)}<template>{E(r["text"])}</template></div>'
  out+=''.join(evidence(item) for item in ex.get('evidence',[]))+'</section>'
 return out+'</section>'
