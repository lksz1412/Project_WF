import fs from 'node:fs'
import path from 'node:path'
import os from 'node:os'
import {fileURLToPath} from 'node:url'

const base = path.dirname(fileURLToPath(import.meta.url))
const output = process.argv[3] || path.resolve(base, '../../..')
const input = path.resolve(base, '../../../theme-fidelity-35')
const cache = process.argv[2]
const template = fs.readFileSync(path.join(base,'viewer.template.html'), 'utf8')
const styleGuide = fs.readFileSync(path.join(os.homedir(),'.agents/skills/skill_LKS_original_visual-design/web_page.md'),'utf8')
const css = styleGuide.split('```css')[1].split('```')[0].replace(/\/\*[\s\S]*?\*\//g,'').trim()
const names = {horde:'호드',orc:'오크',tauren:'타우렌',alliance:'얼라이언스'}
const sizes = {uhd:'3840 × 2160',qhd:'2560 × 1440',fhd:'1920 × 1080'}
const changes = ['horde/uhd','horde/qhd','horde/fhd','orc/fhd','tauren/fhd','tauren/qhd','tauren/uhd','alliance/uhd']
const unmodified = ['orc/qhd','orc/uhd','undead/uhd','dwarf/uhd','troll/uhd']
const webp = f => 'data:image/webp;base64,'+fs.readFileSync(f).toString('base64')
for (const [mode,suffix,label] of [['small','Mobile','모바일 경량판'],['exact','Lossless','무손실판']]) {
 const dir = path.join(cache,mode)
 const assets={}
 const fallback = ['<section class="phone-backup" style="max-width:44rem;margin:auto;padding:16px 0"><style>header,.skip{display:none}</style><h1>테마 보정 비교</h1><p style="margin-top:12px">달라진 8개 배치를 위아래로 비교하세요. 모든 테마와 확대 기능은 브라우저에서 파일을 열면 볼 수 있습니다.</p>']
 for (const pair of changes){
  const [t,k]=pair.split('/')
  const title=names[t]+' · '+sizes[k]
  fallback.push('<h2 style="font-size:19px;margin:32px 0 8px">'+title+'</h2><img style="display:block;width:100%;height:auto" alt="'+title+' 보정 전과 후" loading="lazy" src="'+webp(path.join(dir,pair,'ends.webp'))+'">')
 }
 fallback.push('</section>')
 for (const theme of fs.readdirSync(input,{withFileTypes:true}).filter(d=>d.isDirectory()).map(d=>d.name)){
  for (const k of Object.keys(sizes)){
   const pair=theme+'/'+k
   for (const variant of ['preview','meter','before']){
    const key=pair+'/'+variant
    const f=path.join(input,key+'.png')
    if(variant==='before'){
     if(changes.includes(pair)!==fs.existsSync(f)&&!unmodified.includes(pair))throw Error('Pair mismatch '+pair)
     if(!fs.existsSync(f))continue
     const same=fs.readFileSync(f).equals(fs.readFileSync(path.join(input,pair,'preview.png')))
     if(same!==unmodified.includes(pair))throw Error('Identity mismatch '+pair)
     if(same){assets[key]=assets[pair+'/preview'];continue}
    }
    if(!fs.existsSync(f))throw Error(f)
    assets[key]=webp(path.join(dir,key+'.webp'))
   }
  }
 }
 assets.chat=webp(path.join(cache,'exact','chat.webp'))
 if(Object.keys(assets).length!==98)throw Error('Asset count')
 const html=template.replace('__WEBTOKENS__',()=>css).replaceAll('__EDITION__',label).replace('__ASSETS__',()=>JSON.stringify(assets)).replace('__FALLBACK__',()=>fallback.join('\n'))
 if(/__(?:EDITION|ASSETS|FALLBACK|WEBTOKENS)__/.test(html)||/https?:\/\//i.test(html))throw Error('Check inline page')
 const file=path.join(output,'Devil-Forever-'+suffix+'.html')
 fs.mkdirSync(output,{recursive:true})
 fs.writeFileSync(file,html,{flag:'wx'})
 console.log(path.basename(file),fs.statSync(file).size, 'bytes',Object.keys(assets).length,'assets',changes.length,'comparisons')
}

