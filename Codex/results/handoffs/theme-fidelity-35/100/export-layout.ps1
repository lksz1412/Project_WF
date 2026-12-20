param([string]$RunDirectory,[switch]$TrollLowOnly,[switch]$AllianceOnly)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies (@('System.Drawing.Common','System.Drawing.Primitives','System.Console','System.Collections') + @(Get-ChildItem -LiteralPath $PSHOME -Filter 'System.Private.Windows*.dll' | ForEach-Object FullName)) -TypeDefinition @"
using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
using System.Drawing.Drawing2D;
using System.Runtime.InteropServices;
using System.Collections.Generic;
public static class Layout100 {
 static string V="C:/Users/lksz1/.codex/visualizations/2026/12/20/01a293be-61ce-7ad3-9767-15ee8600293c";
 static string G="C:/Users/lksz1/.codex/generated_images/01a293be-61ce-7ad3-9767-15ee8600293c";
 public static byte[] Read(Bitmap b){byte[] a=new byte[b.Width*b.Height*4];var d=b.LockBits(new Rectangle(0,0,b.Width,b.Height),ImageLockMode.ReadOnly,PixelFormat.Format32bppArgb);try{for(int y=0;y<b.Height;y++)Marshal.Copy(IntPtr.Add(d.Scan0,y*d.Stride),a,y*b.Width*4,b.Width*4);}finally{b.UnlockBits(d);}return a;}
 public static Bitmap Make(byte[] a,int w,int h){Bitmap b=new Bitmap(w,h,PixelFormat.Format32bppArgb);var d=b.LockBits(new Rectangle(0,0,w,h),ImageLockMode.WriteOnly,PixelFormat.Format32bppArgb);try{for(int y=0;y<h;y++)Marshal.Copy(a,y*w*4,IntPtr.Add(d.Scan0,y*d.Stride),w*4);}finally{b.UnlockBits(d);}return b;}
 static Bitmap LoadV(string p){return new Bitmap(Path.Combine(V,p));}
 static Bitmap LoadG(string prefix){string[] files=Directory.GetFiles(G,"exec-"+prefix+"*.png");if(files.Length!=1)throw new Exception("Source ambiguity");return new Bitmap(files[0]);}
 static void Draw(Bitmap dst,Bitmap src,Rectangle to,Rectangle from,bool copy=false){using(Graphics g=Graphics.FromImage(dst))using(ImageAttributes ia=new ImageAttributes()){g.CompositingMode=copy?CompositingMode.SourceCopy:CompositingMode.SourceOver;if(to.Size==from.Size){using(Bitmap exact=src.Clone(from,PixelFormat.Format32bppArgb))g.DrawImageUnscaled(exact,to.X,to.Y);return;}g.InterpolationMode=InterpolationMode.HighQualityBicubic;g.PixelOffsetMode=PixelOffsetMode.Half;ia.SetWrapMode(WrapMode.TileFlipXY);g.DrawImage(src,to,from.X,from.Y,from.Width,from.Height,GraphicsUnit.Pixel,ia);}}
 static Bitmap Screen(string path,int y,int w,int h){using(Bitmap full=LoadV(path))return full.Clone(new Rectangle(0,y,w,h),PixelFormat.Format32bppArgb);}
 static void MirrorDraw(Bitmap dst,Bitmap src,Rectangle to,Rectangle from){using(Graphics g=Graphics.FromImage(dst)){g.InterpolationMode=InterpolationMode.HighQualityBicubic;g.PixelOffsetMode=PixelOffsetMode.Half;g.TranslateTransform(dst.Width,0);g.ScaleTransform(-1,1);g.DrawImage(src,to,from,GraphicsUnit.Pixel);}}
 static void Save(Bitmap b,string path){Directory.CreateDirectory(Path.GetDirectoryName(path));byte[] a=Read(b);b.Save(path,ImageFormat.Png);using(Bitmap p=new Bitmap(path)){if(p.Size!=b.Size)throw new Exception("Size roundtrip");byte[] q=Read(p);for(int i=0;i<a.Length;i++)if(a[i]!=q[i])throw new Exception("RGBA roundtrip");}}
 static Bitmap Extract(Bitmap atlas,int[] q){using(Bitmap raw=atlas.Clone(new Rectangle(q[0],q[1],q[2]-q[0],q[3]-q[1]),PixelFormat.Format32bppArgb)){byte[] a=Read(raw);for(int i=0;i<a.Length;i+=4)if(a[i+3]<=120){a[i]=a[i+1]=a[i+2]=a[i+3]=0;}return Make(a,raw.Width,raw.Height);}}
 static void ClearCaps(Bitmap b,int edge,int rib,int border,int barTop){byte[] a=Read(b);for(int y=0;y<rib;y++)for(int x=0;x<edge+60;x++){if(x>=edge&&y>=barTop-border)continue;for(int side=0;side<2;side++){int xx=side==0?x:b.Width-1-x;Array.Clear(a,(y*b.Width+xx)*4,4);}}using(Bitmap q=Make(a,b.Width,b.Height)){using(Graphics g=Graphics.FromImage(b)){g.CompositingMode=CompositingMode.SourceCopy;g.DrawImageUnscaled(q,0,0);}}}
 static void ChatAlliance(Bitmap b,int[][] cols,int top,int bottom){using(Bitmap texture=LoadV("alliance-bc/navy-velvet-31/alpha-check.png")){int[] panels={0,1,4};int[] sx={12,967,2899};for(int k=0;k<3;k++){int x=cols[panels[k]][0],w=cols[panels[k]][1]-x;using(Bitmap p=new Bitmap(w,bottom-top,PixelFormat.Format32bppArgb)){Draw(p,texture,new Rectangle(0,0,w,p.Height),new Rectangle(sx[k],0,929,280),true);byte[] a=Read(p);for(int i=3;i<a.Length;i+=4)a[i]=176;using(Bitmap q=Make(a,w,p.Height))Draw(b,q,new Rectangle(x,top,w,p.Height),new Rectangle(0,0,w,p.Height),true);}}}}
 static void ChatGreen(Bitmap b,int[][] cols,int top,int bottom){byte[] a=Read(b);foreach(int k in new[]{0,1,4})for(int y=top;y<bottom;y++){double f=(y-top)/(double)(bottom-top-1);double wa=(112-8*f)/255.0;double[] wc={6-2*f,102-48*f,54-40*f};for(int x=cols[k][0];x<cols[k][1];x++){int i=(y*b.Width+x)*4;double sa=a[i+3]/255.0,oa=sa+wa*(1-sa);for(int c=0;c<3;c++)a[i+c]=(byte)Math.Round((a[i+c]*sa+wc[c]*wa*(1-sa))/oa);a[i+3]=(byte)Math.Round(oa*255);}}using(Bitmap q=Make(a,b.Width,b.Height))Draw(b,q,new Rectangle(0,0,b.Width,b.Height),new Rectangle(0,0,b.Width,b.Height),true);}
 static void Columns(Bitmap b,int[][] cols,int top,int bottom){using(Bitmap src=LoadG("4937e661")){int[] sx={26,221,416,611};for(int k=0;k<4;k++){int x=cols[k][1],w=cols[k+1][0]-x;Draw(b,src,new Rectangle(x,top,w,bottom-top),new Rectangle(sx[k],12,119,2050));}}}
 static void Tile(Bitmap b,Bitmap src,Rectangle dest,Rectangle from){for(int y=dest.Y;y<dest.Bottom;y+=from.Height)for(int x=dest.X;x<dest.Right;x+=from.Width){int w=Math.Min(from.Width,dest.Right-x),h=Math.Min(from.Height,dest.Bottom-y);Draw(b,src,new Rectangle(x,y,w,h),new Rectangle(from.X,from.Y,w,h),true);}}
 static void DrawIsolated(Bitmap dst,Bitmap src,Rectangle to,Rectangle from,bool copy=false){using(Bitmap isolated=src.Clone(from,PixelFormat.Format32bppArgb))Draw(dst,isolated,to,new Rectangle(0,0,isolated.Width,isolated.Height),copy);}
 static Bitmap TrollNative(int w,int h,int edge,int border,int[] bar,int[][] cols,int top,int bottom,int stat){Bitmap b=new Bitmap(w,h,PixelFormat.Format32bppArgb);using(Bitmap s=Screen("theme-review-troll/troll-frame.png",1616,3840,536)){
  using(Bitmap rail=new Bitmap(256,top-bar[3],PixelFormat.Format32bppArgb)){DrawIsolated(rail,s,new Rectangle(0,0,rail.Width,rail.Height),new Rectangle(1100,188,256,28),true);Tile(b,rail,new Rectangle(0,bar[3],w,top-bar[3]),new Rectangle(0,0,256,rail.Height));}
  DrawIsolated(b,s,new Rectangle(edge,bar[1]-border,bar[2]-bar[0]+2*border,border),new Rectangle(433,96,2974,12),true);
  DrawIsolated(b,s,new Rectangle(edge,bar[1],border,bar[3]-bar[1]),new Rectangle(433,108,12,80),true);
  DrawIsolated(b,s,new Rectangle(bar[2],bar[1],border,bar[3]-bar[1]),new Rectangle(3395,108,12,80),true);
  for(int k=0;k<5;k++){int x=cols[k][0],ww=cols[k][1]-x;int[] sc={12,967,1922,2593,2899};int[] sw={929,929,645,280,929};DrawIsolated(b,s,new Rectangle(x,top,ww,bottom-top),new Rectangle(sc[k],216,sw[k],280),true);}
  DrawIsolated(b,s,new Rectangle(0,top,border,bottom-top),new Rectangle(0,216,12,280),true);DrawIsolated(b,s,new Rectangle(w-border,top,border,bottom-top),new Rectangle(3828,216,12,280),true);
  for(int k=0;k<4;k++)DrawIsolated(b,s,new Rectangle(cols[k][1],top,cols[k+1][0]-cols[k][1],bottom-top),new Rectangle(new[]{941,1896,2567,2873}[k],216,26,280),true);
  using(Bitmap rail=new Bitmap(256,border,PixelFormat.Format32bppArgb)){DrawIsolated(rail,s,new Rectangle(0,0,256,border),new Rectangle(1100,496,256,12),true);Tile(b,rail,new Rectangle(0,bottom,w,border),new Rectangle(0,0,256,border));}
  using(Bitmap strip=new Bitmap(256,stat,PixelFormat.Format32bppArgb)){DrawIsolated(strip,s,new Rectangle(0,0,256,stat),new Rectangle(1100,508,256,28),true);Tile(b,strip,new Rectangle(0,bottom+border,w,stat),new Rectangle(0,0,256,stat));}
 }return b;}
 static Bitmap Base(string theme,string preset,string hand,int w,int h,int ys,int edge,int border,int[] bar,int[][] cols,int top,int bottom,int stat){
  Bitmap b;
  if(theme=="alliance"){b=Screen("alliance-bc/"+preset+"-layout.png",ys,w,h);ChatAlliance(b,cols,top,bottom);}
  else if(theme=="undead"){
   b=new Bitmap(Path.Combine(hand,"../98/base/undead-"+preset+".png"));
   if(preset=="uhd"){using(Bitmap src=Screen("alliance-bc/undead-no-caps.png",ys,w,h))Draw(b,src,new Rectangle(0,216,w,h-216),new Rectangle(0,216,w,h-216),true);}
   else ClearCaps(b,edge,bar[3],border,bar[1]);ChatGreen(b,cols,top,bottom);Columns(b,cols,top,bottom);
  }
  else if(theme=="dwarf") {b=preset=="uhd"?Screen("dwarf-orc-concepts/dwarf-base.png",ys,w,h):new Bitmap(Path.Combine(hand,"../98/base/dwarf-"+preset+".png"));if(preset!="uhd")ClearCaps(b,edge,bar[3],border,bar[1]);}
  else b=preset=="uhd"?Screen("theme-review-troll/troll-frame.png",ys,w,h):TrollNative(w,h,edge,border,bar,cols,top,bottom,stat);
  return b;
 }
 static void UhdArt(Bitmap b,string theme){
  if(theme=="alliance")using(Bitmap s=LoadG("0120dca5")){Draw(b,s,new Rectangle(114,80,314,129),new Rectangle(123,40,1740,714));MirrorDraw(b,s,new Rectangle(114,80,314,129),new Rectangle(123,40,1740,714));}
  if(theme=="dwarf")using(Bitmap s=LoadG("40f0988a")){Draw(b,s,new Rectangle(229,96,210,12),new Rectangle(63,24,1090,50));Draw(b,s,new Rectangle(229,108,210,84),new Rectangle(63,74,1090,450));Draw(b,s,new Rectangle(3401,96,186,12),new Rectangle(204,658,964,50));Draw(b,s,new Rectangle(3401,108,186,84),new Rectangle(204,708,964,450));}
  if(theme=="troll"){
   using(Bitmap s=LoadG("34375dda"))Draw(b,s,new Rectangle(6,69,437,145),new Rectangle(0,2,2172,720));
   using(Graphics gr=Graphics.FromImage(b)){
    gr.InterpolationMode=InterpolationMode.HighQualityBicubic;gr.PixelOffsetMode=PixelOffsetMode.Half;gr.TranslateTransform(3840,0);gr.ScaleTransform(-1,1);
    gr.SetClip(new Rectangle(0,0,336,536));using(Bitmap s=LoadG("04903663"))gr.DrawImage(s,new Rectangle(6,69,437,145),new Rectangle(0,2,2172,720),GraphicsUnit.Pixel);
    gr.SetClip(new Rectangle(336,0,107,536));using(Bitmap s=LoadG("eaa328ce"))gr.DrawImage(s,new Rectangle(6,69,437,145),new Rectangle(0,2,2172,720),GraphicsUnit.Pixel);
   }
  }
 }
 static readonly int[][] Compact={new[]{49,97,471,387},new[]{552,97,975,387},new[]{51,475,477,732},new[]{547,478,974,732},new[]{72,828,482,1078},new[]{543,826,942,1077},new[]{49,1170,483,1471},new[]{544,1202,975,1468}};
 static readonly int[][] Medium={new[]{245,12,843,229},new[]{932,13,1528,229},new[]{30,247,846,447},new[]{928,247,1744,447},new[]{300,480,847,660},new[]{927,480,1410,659},new[]{50,666,858,876},new[]{921,693,1724,870}};
 static void NativeArt(Bitmap b,string theme,string preset,string hand,int edge,int border,int rib){int ti=Array.IndexOf(new[]{"alliance","undead","dwarf","troll"},theme);using(Bitmap atlas=new Bitmap(Path.Combine(hand,preset=="fhd"?"compact.png":"medium.png"))){for(int side=0;side<2;side++)using(Bitmap s=Extract(atlas,(preset=="fhd"?Compact:Medium)[ti*2+side])){
   int ww=preset=="fhd"?(theme=="alliance"||theme=="troll"?57:55):theme=="alliance"?190:theme=="dwarf"?205:229;
   if(theme=="dwarf"&&side==1&&preset=="qhd")ww=183;
   int hh=(int)Math.Round(ww*(double)s.Height/s.Width),baseY=rib;
   if(theme=="alliance"||theme=="troll")baseY+=preset=="fhd"?5:8;
   if(theme=="dwarf")hh=rib-(preset=="fhd"?60:68);
   int right=edge+(theme=="alliance"||theme=="troll"?2:0);int xx=side==0?right-ww:b.Width-right;
   Rectangle to=new Rectangle(xx,baseY-hh,ww,hh);
   using(Graphics gr=Graphics.FromImage(b)){gr.SetClip(new Rectangle(side==0?0:b.Width-edge-border,0,edge+border,rib+border*2));gr.InterpolationMode=InterpolationMode.HighQualityBicubic;gr.PixelOffsetMode=PixelOffsetMode.Half;gr.DrawImage(s,to,new Rectangle(0,0,s.Width,s.Height),GraphicsUnit.Pixel);}
  }}
 }
 static void FixAlliance(Bitmap b,int[] bar,int gap){byte[] a=Read(b);int w=b.Width;for(int y=bar[1]-gap;y<bar[3]+gap;y++)for(int x=bar[0]-gap;x<bar[2]+gap;x++){
  bool top=y<bar[1],left=x<bar[0],right=x>=bar[2],bottom=y>=bar[3];if(!(top||left||right||bottom))continue;
  int i=(y*w+x)*4;bool fill=top||left||right;
  if(fill&&a[i+3]<255){int sx=left?bar[0]-gap-1:right?bar[2]+gap:x,sy=top?bar[1]-gap-1:y;int j=(sy*w+sx)*4;for(int c=0;c<3;c++)a[i+c]=a[j+c];a[i+3]=255;}
  if(bottom)a[i+3]=255;
 }using(Bitmap q=Make(a,b.Width,b.Height))Draw(b,q,new Rectangle(0,0,b.Width,b.Height),new Rectangle(0,0,b.Width,b.Height),true);}
 static void RestoreProtected(byte[] a,string theme,string preset,string hand,int w,int h,int ys,int edge,int border,int[] bar,int[][] cols,int top,int bottom){
  Bitmap source=null;
  if(theme=="alliance")source=Screen("alliance-bc/"+preset+"-layout.png",ys,w,h);
  else if(theme=="undead"||theme=="dwarf")source=preset!="uhd"?new Bitmap(Path.Combine(hand,"../98/base/"+theme+"-"+preset+".png")):Screen(theme=="undead"?"alliance-bc/undead-no-caps.png":"dwarf-orc-concepts/dwarf-base.png",ys,w,h);
  else if(preset=="uhd")source=Screen("theme-review-troll/troll-frame.png",ys,w,h);
  if(source==null)return;
  using(source){byte[] raw=Read(source);
   if(theme=="undead"&&preset=="uhd")using(Bitmap original=new Bitmap(Path.Combine(hand,"../98/base/undead-uhd.png"))){byte[] upper=Read(original);Buffer.BlockCopy(upper,0,raw,0,w*216*4);}
   int gap=preset=="uhd"?2:1;
   for(int y=0;y<h;y++)for(int x=0;x<w;x++){
    bool allow=false;
    if(theme=="alliance")allow=y<top&&(x<edge+border||x>=w-edge-border)||x>=bar[0]-gap&&x<bar[2]+gap&&y>=bar[1]-gap&&y<bar[3]+gap&&(x<bar[0]||x>=bar[2]||y<bar[1]||y>=bar[3]);
    else if(theme=="troll")allow=y>=69&&y<214&&(x>=6&&x<443||x>=w-443&&x<w-6);
    else if(preset!="uhd")allow=y<bar[3]&&(x<edge||x>=w-edge)||y<bar[1]-border&&(x<edge+60||x>=w-edge-60);
    else if(theme=="dwarf")allow=y>=96&&y<192&&(x>=229&&x<439||x>=3401&&x<3587);
    if(theme=="alliance"||theme=="undead")foreach(int k in new[]{0,1,4})if(y>=top&&y<bottom&&x>=cols[k][0]&&x<cols[k][1])allow=true;
    if(theme=="undead")for(int k=0;k<4;k++)if(y>=top&&y<bottom&&x>=cols[k][1]&&x<cols[k+1][0])allow=true;
    if(!allow)Buffer.BlockCopy(raw,(y*w+x)*4,a,(y*w+x)*4,4);
   }
  }
 }
 static double Lin(int n){double v=n/255.0;return v<=.04045?v/12.92:Math.Pow((v+.055)/1.055,2.4);}
 public static void Export(string hand,string dest,string beforeDir,string theme,string preset,int w,int h,int ys,int edge,int border,int[] bar,int[][] cols,int top,int bottom,int stat,bool preserveBefore){
  using(Bitmap b=Base(theme,preset,hand,w,h,ys,edge,border,bar,cols,top,bottom,stat)){
   byte[] approvedAlliance=null;
   if(preset=="uhd"){UhdArt(b,theme);if(theme=="alliance")approvedAlliance=Read(b);if(theme!="undead"&&!preserveBefore)Save(b,Path.Combine(beforeDir,theme+".png"));}else NativeArt(b,theme,preset,hand,edge,border,bar[3]);
   if(theme=="alliance")FixAlliance(b,bar,preset=="uhd"?2:1);
   byte[] a=Read(b);RestoreProtected(a,theme,preset,hand,w,h,ys,edge,border,bar,cols,top,bottom);
   if(approvedAlliance!=null)for(int y=0;y<h;y++)for(int x=0;x<w;x++){bool rim=x>=443&&x<3397&&y>=106&&y<190&&!(x>=445&&x<3395&&y>=108&&y<188);if(!rim)Buffer.BlockCopy(approvedAlliance,(y*w+x)*4,a,(y*w+x)*4,4);}
   if(theme=="undead"&&preset=="uhd")using(Bitmap original=new Bitmap(Path.Combine(hand,"../98/base/undead-uhd.png"))){byte[] raw=Read(original);Buffer.BlockCopy(raw,0,a,0,w*216*4);}
   int buttonPixels=0;for(int y=bar[1];y<bar[3];y++)for(int x=bar[0];x<bar[2];x++)if(a[(y*w+x)*4+3]!=0)buttonPixels++;if(buttonPixels!=0)throw new Exception(theme+" "+preset+" button pixels "+buttonPixels);
   List<double> lum=new List<double>();int amin=255;for(int y=bottom+border;y<h;y++)for(int x=0;x<w;x++){int i=(y*w+x)*4;amin=Math.Min(amin,a[i+3]);lum.Add(.2126*Lin(a[i+2])+.7152*Lin(a[i+1])+.0722*Lin(a[i]));}lum.Sort();double contrast=1.05/(lum[(int)Math.Ceiling(lum.Count*.95)-1]+.05);
   if(contrast<4.5||amin!=255)throw new Exception(theme+" "+preset+" status contrast="+contrast+" alpha="+amin);
   using(Bitmap exact=Make(a,w,h)){Save(exact,Path.Combine(dest,theme,preset,"hud.png"));if(theme=="undead"&&preset=="uhd")Save(exact,Path.Combine(beforeDir,theme+".png"));}Console.WriteLine("PASS "+theme+"/"+preset+" "+w+"x"+h+" openingAlphaPixels="+buttonPixels+" statusAlpha="+amin+" contrast="+contrast.ToString("F3")+" PNG roundtrip=0");
  }
 }
 public static void Proof(string dest,string beforeDir,string output){using(Bitmap sheet=new Bitmap(2300,12*280,PixelFormat.Format32bppArgb))using(Graphics gr=Graphics.FromImage(sheet))using(Font f=new Font("Consolas",13)){gr.Clear(Color.FromArgb(255,42,47,51));int row=0;foreach(string t in new[]{"alliance","undead","dwarf","troll"})foreach(string p in new[]{"fhd","qhd","uhd"}){int y=row++*280;gr.DrawString(t+"/"+p+" native corners | "+(p=="uhd"?"BEFORE / AFTER":"NEW NATIVE (no approved lower-res before)"),f,Brushes.White,5,y);using(Bitmap b=new Bitmap(Path.Combine(dest,t,p,"hud.png"))){int e=p=="fhd"?55:p=="qhd"?229:433;int cw=e+40,ch=p=="uhd"?230:180;gr.DrawImage(b,new Rectangle(1150,y+30,cw,ch),new Rectangle(0,0,cw,ch),GraphicsUnit.Pixel);gr.DrawImage(b,new Rectangle(1700,y+30,cw,ch),new Rectangle(b.Width-cw,0,cw,ch),GraphicsUnit.Pixel);if(p=="uhd")using(Bitmap a=new Bitmap(Path.Combine(beforeDir,t+".png"))){gr.DrawImage(a,new Rectangle(0,y+30,cw,ch),new Rectangle(0,0,cw,ch),GraphicsUnit.Pixel);gr.DrawImage(a,new Rectangle(550,y+30,cw,ch),new Rectangle(a.Width-cw,0,cw,ch),GraphicsUnit.Pixel);}else{gr.DrawImage(b,new Rectangle(0,y+30,1100,190),new Rectangle(0,0,b.Width,b.Height),GraphicsUnit.Pixel);}gr.DrawImage(b,new Rectangle(1150,y+260,1000,18),new Rectangle(0,b.Height-18,1000,18),GraphicsUnit.Pixel);}}Save(sheet,output);}}
}
"@
$root=(Resolve-Path (Join-Path $PSScriptRoot '../../../..')).Path
$geometry=Get-Content -LiteralPath (Join-Path $PSScriptRoot '../98/geometry.json') -Raw | ConvertFrom-Json
$dest=Join-Path $root 'results/theme-fidelity-35'
$before=Join-Path $PSScriptRoot 'before'
$proof=Join-Path $PSScriptRoot 'proof100.png'
if($RunDirectory){$dest=Join-Path $RunDirectory 'theme-fidelity-35';$before=Join-Path $RunDirectory 'before';$proof=Join-Path $RunDirectory 'proof100.png'}
foreach($theme in @('alliance','undead','dwarf','troll')){foreach($preset in @('fhd','qhd','uhd')){
 if($AllianceOnly -and ($theme -ne 'alliance' -or $preset -ne 'uhd')){continue}
 if($TrollLowOnly -and ($theme -ne 'troll' -or $preset -eq 'uhd')){continue}
 $g=$geometry.$preset
 $cols=[int[][]]@($g.cols | ForEach-Object {,[int[]]$_})
 [Layout100]::Export($PSScriptRoot,$dest,$before,$theme,$preset,$g.width,$g.height,$g.yStart,$g.edge,$g.border,[int[]]$g.bar,$cols,$g.top,$g.bottom,$g.stat,[bool]$AllianceOnly)
}}
[Layout100]::Proof($dest,$before,$proof)
if($AllianceOnly){'PASS alliance UHD rim rounding correction and proof100; before preserved.'}elseif($TrollLowOnly){'PASS troll FHD/QHD isolated materials and proof100.'}else{'PASS 12 native PNGs, 4 original UHD masters, proof100.'}

