param([string]$RunDirectory,[switch]$FhdCapsOnly)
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
public static class Layout99 {
 public static byte[] Read(Bitmap b) {
  byte[] a=new byte[b.Width*b.Height*4]; var d=b.LockBits(new Rectangle(0,0,b.Width,b.Height),ImageLockMode.ReadOnly,PixelFormat.Format32bppArgb);
  try { for(int y=0;y<b.Height;y++) Marshal.Copy(IntPtr.Add(d.Scan0,y*d.Stride),a,y*b.Width*4,b.Width*4); } finally {b.UnlockBits(d);} return a;
 }
 public static Bitmap Make(byte[] a,int w,int h) {
  Bitmap b=new Bitmap(w,h,PixelFormat.Format32bppArgb); var d=b.LockBits(new Rectangle(0,0,w,h),ImageLockMode.WriteOnly,PixelFormat.Format32bppArgb);
  try {for(int y=0;y<h;y++) Marshal.Copy(a,y*w*4,IntPtr.Add(d.Scan0,y*d.Stride),w*4);}finally{b.UnlockBits(d);}return b;
 }
 public static Bitmap Sprite(Bitmap atlas,int x0,int y0,int x1,int y1,string name) {
  byte[] a=Read(atlas); int l=x1,r=x0,t=y1,b=y0;
  for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++)if(a[(y*atlas.Width+x)*4+3]>125){l=Math.Min(l,x);r=Math.Max(r,x);t=Math.Min(t,y);b=Math.Max(b,y);}
  if(r<l)throw new Exception("Empty sprite");
  Console.WriteLine("SPRITE "+name+" alpha>125 ["+l+","+t+","+(r+1)+","+(b+1)+"] size="+(r-l+1)+"x"+(b-t+1));
  return atlas.Clone(new Rectangle(l,t,r-l+1,b-t+1),PixelFormat.Format32bppArgb);
 }
 public static Bitmap Resize(Bitmap b,int w,int h) {
  Bitmap o=new Bitmap(w,h,PixelFormat.Format32bppArgb);
  using(Graphics g=Graphics.FromImage(o))using(ImageAttributes ia=new ImageAttributes()) {g.CompositingMode=CompositingMode.SourceCopy;g.InterpolationMode=InterpolationMode.HighQualityBicubic;g.PixelOffsetMode=PixelOffsetMode.HighQuality;ia.SetWrapMode(WrapMode.TileFlipXY);g.DrawImage(b,new Rectangle(0,0,w,h),0,0,b.Width,b.Height,GraphicsUnit.Pixel,ia);}return o;
 }
 static void Put(byte[] a,bool[] allowed,int w,int h,Bitmap sprite,int left,int top,bool flip,int edge,int clearTop) {
  byte[] s=Read(sprite);
  for(int y=0;y<sprite.Height;y++)for(int x=0;x<sprite.Width;x++) {
   int xx=left+x, yy=top+y;if(xx<0||(xx>=edge&&yy>=clearTop)||xx>=edge+60||yy<0||yy>=h)continue;int sx=x;int j=(y*sprite.Width+sx)*4;
   int tx=flip?w-1-xx:xx;int i=(yy*w+tx)*4; double sa=s[j+3]/255.0;if(sa==0)continue;allowed[yy*w+tx]=true;double da=a[i+3]/255.0,oa=sa+da*(1-sa);
   for(int c=0;c<3;c++)a[i+c]=(byte)Math.Round((s[j+c]*sa+a[i+c]*da*(1-sa))/oa);a[i+3]=(byte)Math.Round(oa*255);
  }
 }
 static double Linear(int v) {double c=v/255.0;return c<=0.04045?c/12.92:Math.Pow((c+0.055)/1.055,2.4);}
 static double Contrast(byte[] a,int w,int start,int rows) {
  List<double> lum=new List<double>();for(int y=start;y<start+rows;y++)for(int x=0;x<w;x++){int i=(y*w+x)*4;if(a[i+3]!=255)throw new Exception("Status alpha");lum.Add(.2126*Linear(a[i+2])+.7152*Linear(a[i+1])+.0722*Linear(a[i]));}
  lum.Sort();return 1.05/(lum[(int)Math.Ceiling(lum.Count*.95)-1]+.05);
 }
 public static string Export(string input,string output,Bitmap sprite,string theme,string preset,int w,int h,int edge,int barTop,int rib,int border,int statusTop,int stat) {
  using(Bitmap original=new Bitmap(input)) {
   if(original.Width!=w||original.Height!=h)throw new Exception("Input size");byte[] before=Read(original),a=(byte[])before.Clone();bool[] allowed=new bool[w*h];
   bool replace=theme=="horde"||preset=="fhd";
   int rail=rib+(preset=="uhd"?8:4);
   int spriteHeight=0;
   if(replace){
    int over=0; if(theme=="horde") for(int x=edge;x<edge+60;x++)for(int y=0;y<barTop-border;y++)if(before[(y*w+x)*4+3]>0||before[(y*w+w-1-x)*4+3]>0)over=x-edge+1;
    for(int y=0;y<rail;y++)for(int x=0;x<edge+over;x++) {
     bool clear=x<edge&&y<rib || x>=edge&&y<barTop-border;
     for(int side=0;side<2;side++){int xx=side==0?x:w-1-x;int i=(y*w+xx)*4;
      if(clear){Array.Clear(a,i,4);allowed[y*w+xx]=true;}
      if(x<edge&&y>=rib){Buffer.BlockCopy(before,(y*w+w/2)*4,a,i,4);allowed[y*w+xx]=true;}
     }
    }
    spriteHeight=theme=="orc"?36:theme=="tauren"?26:preset=="fhd"?44:preset=="qhd"?99:143;
    int sw=theme=="horde"&&preset!="fhd"?(int)Math.Round(sprite.Width*(double)spriteHeight/sprite.Height):55;
    int shift=theme=="horde"?(preset=="fhd"?6:preset=="qhd"?8:21):0;
    using(Bitmap scaled=Resize(sprite,sw,spriteHeight)) {
     Put(a,allowed,w,h,scaled,edge-sw+shift,rail-spriteHeight,false,edge,barTop-border);
     Put(a,allowed,w,h,scaled,edge-sw+shift,rail-spriteHeight,true,edge,barTop-border);
    }
   }
   if(preset=="fhd"&&theme!="horde") for(int y=118;y<=124;y++)for(int x=0;x<55;x++)for(int side=0;side<2;side++){int xx=side==0?x:w-1-x;Buffer.BlockCopy(before,(y*w+w/2-27+x)*4,a,(y*w+xx)*4,4);allowed[y*w+xx]=true;}
   double cb=0,ca=0;
   if(theme=="tauren") {
    cb=Contrast(before,w,statusTop,stat);
    for(int y=statusTop;y<statusTop+stat;y++)for(int x=0;x<w;x++){int i=(y*w+x)*4;int[] brown={9,19,35};for(int c=0;c<3;c++)a[i+c]=(byte)Math.Round(a[i+c]*.52+brown[c]*.48);allowed[y*w+x]=true;}
    ca=Contrast(a,w,statusTop,stat);if(ca<5.5)throw new Exception("Status contrast "+ca);
   }
   int changed=0,outside=0;
   for(int i=0;i<w*h;i++){bool diff=false;for(int c=0;c<4;c++)if(a[i*4+c]!=before[i*4+c])diff=true;if(diff){changed++;if(!allowed[i])outside++;}}
   if(outside!=0)throw new Exception("Outside affected regions");
   Directory.CreateDirectory(Path.GetDirectoryName(output));using(Bitmap b=Make(a,w,h))b.Save(output,ImageFormat.Png);
   using(Bitmap b=new Bitmap(output)){byte[] round=Read(b);if(b.Width!=w||b.Height!=h)throw new Exception("Output size");for(int i=0;i<a.Length;i++)if(round[i]!=a[i])throw new Exception("PNG round trip");}
   int lh=0,rh=0,gaps=0;
   if(replace){for(int y=0;y<rail;y++){bool l=false,r=false;for(int x=0;x<edge;x++){if(a[(y*w+x)*4+3]>125)l=true;if(a[(y*w+w-1-x)*4+3]>125)r=true;}if(l)lh++;if(r)rh++;}
    for(int y=rail;y<rail+4;y++)for(int x=0;x<edge;x++)if(a[(y*w+x)*4+3]==0||a[(y*w+w-1-x)*4+3]==0)gaps++;
    if(gaps!=0)throw new Exception("Rail join gap");if(preset=="fhd"&&theme!="horde"&&(lh<20||rh<20))throw new Exception("Small height");
   }
   return String.Format("PASS {0}/{1} {2}x{3} changed={4} outsideRGBA={5} statusContrast={6:F3}->{7:F3} opaqueRowsL/R={8}/{9} railGap={10}",theme,preset,w,h,changed,outside,cb,ca,lh,rh,gaps);
  }
 }
 public static void Proof(string root,string dest,string output,int[] edges,int[] ribs,int[] starts,int[] stats) {
  using(Bitmap sheet=new Bitmap(2300,9*280,PixelFormat.Format32bppArgb))using(Graphics g=Graphics.FromImage(sheet))using(Font font=new Font("Consolas",12)) {
   g.Clear(Color.FromArgb(255,39,43,47));int row=0;
   foreach(string theme in new[]{"orc","tauren","horde"})for(int p=0;p<3;p++){
    string preset=new[]{"fhd","qhd","uhd"}[p];int yy=row++*280;g.DrawString(theme+" "+preset+" | BEFORE: LEFT / RIGHT / STATUS",font,Brushes.White,5,yy+4);g.DrawString(theme+" "+preset+" | AFTER: LEFT / RIGHT / STATUS (native 1:1)",font,Brushes.White,1155,yy+4);
    using(Bitmap before=new Bitmap(Path.Combine(root,theme+"-"+preset+".png")))using(Bitmap after=new Bitmap(Path.Combine(dest,theme,preset,"hud.png"))){
     int cw=edges[p]+35,ch=ribs[p]+18;
     for(int k=0;k<2;k++){Bitmap b=k==0?before:after;int dx=k*1150;
      g.DrawImage(b,new Rectangle(dx,yy+30,cw,ch),new Rectangle(0,0,cw,ch),GraphicsUnit.Pixel);
      g.DrawImage(b,new Rectangle(dx+550,yy+30,cw,ch),new Rectangle(b.Width-cw,0,cw,ch),GraphicsUnit.Pixel);
      g.DrawImage(b,new Rectangle(dx,yy+248,1000,stats[p]),new Rectangle(0,starts[p],1000,stats[p]),GraphicsUnit.Pixel);
     }
    }
   }sheet.Save(output,ImageFormat.Png);
  }
 }
}
"@
$hudRoot=(Resolve-Path (Join-Path $PSScriptRoot '../../../..')).Path
$geometry=Get-Content -LiteralPath (Join-Path $PSScriptRoot '../98/geometry.json') -Raw | ConvertFrom-Json
$dest=Join-Path $hudRoot 'results/theme-fidelity-35'
if($RunDirectory){$dest=Join-Path $RunDirectory 'theme-fidelity-35'}
$proof=if($RunDirectory){Join-Path $RunDirectory 'proof.png'}else{Join-Path $PSScriptRoot 'proof.png'}
$atlas=[Drawing.Bitmap]::new((Join-Path $PSScriptRoot 'metals.png'))
$parts=@{}
try {
 $parts.orc=[Layout99]::Sprite($atlas,0,0,408,390,'orc')
 $parts.tauren=[Layout99]::Sprite($atlas,410,0,877,390,'tauren')
 $parts.fhd=[Layout99]::Sprite($atlas,880,0,1254,390,'hammer-fhd')
 $parts.qhd=[Layout99]::Sprite($atlas,0,410,1254,760,'hammer-qhd')
 $parts.uhd=[Layout99]::Sprite($atlas,0,780,1254,1200,'hammer-uhd')
 foreach($theme in @('orc','tauren','horde')) {foreach($preset in @('fhd','qhd','uhd')) {
  if($FhdCapsOnly -and ($preset -ne 'fhd' -or $theme -eq 'horde')){continue}
  $g=$geometry.$preset
  $sprite=if($theme -eq 'horde'){$parts.$preset}else{$parts.$theme}
  [Layout99]::Export((Join-Path $PSScriptRoot "../98/base/$theme-$preset.png"),(Join-Path $dest "$theme/$preset/hud.png"),$sprite,$theme,$preset,$g.width,$g.height,$g.edge,$g.bar[1],$g.bar[3],$g.border,($g.bottom+$g.border),$g.stat)
 }}
 [Layout99]::Proof((Join-Path $PSScriptRoot '../98/base'),$dest,$proof,@(55,229,433),@(114,132,188),@(316,368,508),@(22,24,28))
 if($FhdCapsOnly){'PASS two FHD caps re-exported and proof regenerated; all written PNG round-trip RGBA verified.'}else{'PASS nine native PNGs and proof; all PNG round-trip RGBA verified.'}
} finally {$atlas.Dispose();foreach($part in $parts.Values){$part.Dispose()}}





