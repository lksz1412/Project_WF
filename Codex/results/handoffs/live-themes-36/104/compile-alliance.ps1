param([Parameter(Mandatory)][string]$RunDirectory)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies (@('System.Drawing.Common','System.Drawing.Primitives','System.Console') + @(Get-ChildItem -LiteralPath $PSHOME -Filter 'System.Private.Windows*.dll' | ForEach-Object FullName)) -TypeDefinition @'
using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
public static class AllianceFrame {
 public static byte[] Read(Bitmap b) { var a=new byte[b.Width*b.Height*4];var d=b.LockBits(new Rectangle(0,0,b.Width,b.Height),ImageLockMode.ReadOnly,PixelFormat.Format32bppArgb);try{for(int y=0;y<b.Height;y++)Marshal.Copy(IntPtr.Add(d.Scan0,y*d.Stride),a,y*b.Width*4,b.Width*4);}finally{b.UnlockBits(d);}return a; }
 public static void Save(byte[] a,int w,int h,string path){Directory.CreateDirectory(Path.GetDirectoryName(path));using(var b=new Bitmap(w,h,PixelFormat.Format32bppArgb)){var d=b.LockBits(new Rectangle(0,0,w,h),ImageLockMode.WriteOnly,PixelFormat.Format32bppArgb);try{for(int y=0;y<h;y++)Marshal.Copy(a,y*w*4,IntPtr.Add(d.Scan0,y*d.Stride),w*4);}finally{b.UnlockBits(d);}b.Save(path,ImageFormat.Png);}using(var b=new Bitmap(path)){var q=Read(b);for(int i=0;i<a.Length;i++)if(a[i]!=q[i])throw new Exception("PNG roundtrip");}}
 static void Copy(byte[] a,int dst,byte[] s,int src){Buffer.BlockCopy(s,src,a,dst,4);}
 public static void Compile(string input,string output,int[] bar,int top,int edge,int border,string preset,string artFile,string atlasFile){using(var b=new Bitmap(input)){
  int w=b.Width,h=b.Height;var s=Read(b);var mask=ArtMask(w,h,preset,edge,bar[3],artFile,atlasFile);var a=(byte[])s.Clone();
  int start=bar[3],stripe=preset=="uhd"?10:preset=="qhd"?7:6,sourceTop=bar[1]-stripe;
  int barStripe=start+(preset=="uhd"?3:1),barGold=barStripe+2,gold=top-3-(preset=="uhd"?1:0);
  int postOuter=preset=="uhd"?417:preset=="qhd"?218:47,goldOuter=bar[0]-stripe,postGold=goldOuter+2;
  int span=bar[2]-bar[0],grainRows=Math.Max(3,stripe-3),grainTop=sourceTop-grainRows;
  double[,] average=new double[grainRows,3],spread=new double[grainRows,3];
  for(int row=0;row<grainRows;row++)for(int c=0;c<3;c++){
   double sum=0,square=0;for(int x=bar[0]+20;x<bar[2]-20;x++){double v=s[((grainTop+row)*w+x)*4+c];sum+=v;square+=v*v;}
   int n=span-40;average[row,c]=sum/n;spread[row,c]=Math.Sqrt(Math.Max(.01,square/n-average[row,c]*average[row,c]));
  }
  var metal=(byte[])s.Clone();int fadeStart=start-2*border;
  // The rail and both full-width post ends share the same original silver grain and light field.
  for(int y=fadeStart;y<top;y++)for(int x=0;x<w;x++){
   int row=((y-start)%grainRows+grainRows)%grainRows,sx=bar[0]+(x%span),i=(y*w+x)*4;
   double t=Math.Max(0,Math.Min(1,(y-start)/(double)(top-start-1)));t=t*t*(3-2*t);
   for(int c=0;c<3;c++){double grain=(s[((grainTop+row)*w+sx)*4+c]-average[row,c])/spread[row,c];metal[i+c]=(byte)Math.Round(Math.Max(0,Math.Min(255,53+25*t+3.5*grain)));}metal[i+3]=255;
  }
  for(int y=start;y<top;y++)for(int x=0;x<w;x++){int i=(y*w+x)*4;if(mask[i+3]==0)Copy(a,i,metal,i);}
  for(int side=0;side<2;side++)for(int y=fadeStart;y<start;y++)for(int x=postOuter;x<goldOuter;x++){
   int xx=side==0?x:w-1-x,i=(y*w+xx)*4;if(mask[i+3]>0||s[i+3]==0)continue;
   double t=(y-fadeStart)/(double)(start-1-fadeStart);t=t*t*(3-2*t);
   for(int c=0;c<3;c++)a[i+c]=(byte)Math.Round(s[i+c]*(1-t)+metal[i+c]*t);
  }
  for(int y=top;y<top+2*border;y++)for(int x=0;x<border;x++)for(int side=0;side<2;side++){
   int xx=side==0?x:w-1-x;Copy(a,(y*w+xx)*4,s,((top+2*border)*w+xx)*4);
  }
  // The inner grooves face the openings, and the outer bevels fade back into the shared silver.
  int postMid=(bar[1]+start)/2,barEnd=barGold+3;
  for(int y=start;y<=barEnd;y++)for(int x=goldOuter;x<w-goldOuter;x++){
   int i=(y*w+x)*4;if(mask[i+3]>0)continue;
   int xx=Math.Min(x,w-1-x),sx=bar[0]+((x-bar[0])%span+span)%span,sy=sourceTop+3+barGold-y;
   bool vertical=xx<bar[0]&&xx-goldOuter<=barEnd-y;
   if(preset=="fhd")sy=Math.Min(bar[1]-1,sy);
   int source=vertical?((postMid+y-start)*w+(x<w/2?xx:w-1-xx))*4:(sy*w+sx)*4;
   Copy(a,i,s,source);a[i+3]=255;
   if(!vertical&&y>=barGold+2){double mix=y==barGold+2?.25:.7;for(int c=0;c<3;c++)a[i+c]=(byte)Math.Round(a[i+c]*(1-mix)+metal[i+c]*mix);}
  }
  for(int y=top-stripe;y<top;y++)for(int x=0;x<w;x++){
   int i=(y*w+x)*4;if(mask[i+3]>0)continue;int sx=bar[0]+x%span;
   int sy=sourceTop+Math.Max(0,y-(gold-2));Copy(a,i,s,(sy*w+sx)*4);a[i+3]=255;
   if(y<gold-1){double weight=.4*(y-(top-stripe))/(double)Math.Max(1,gold-2-(top-stripe));weight=Math.Max(0,Math.Min(.4,weight));for(int c=0;c<3;c++)a[i+c]=(byte)Math.Round(metal[i+c]*(1-weight)+a[i+c]*weight);}
  }
  int protectedDiff=0,changed=0,holes=0,artDiff=0,cornerAlpha=0,railHoles=0;
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){int i=(y*w+x)*4;bool diff=false;for(int c=0;c<4;c++)diff|=a[i+c]!=s[i+c];if(!diff)continue;changed++;if(mask[i+3]>0)artDiff++;
   bool allow=y>=start&&y<top || y>=top&&y<top+2*border&&(x<border||x>=w-border) || y>=fadeStart&&y<start&&(x>=postOuter&&x<bar[0]||x>=w-bar[0]&&x<w-postOuter);if(!allow)protectedDiff++;
  }
  for(int y=bar[1];y<bar[3];y++)for(int x=bar[0];x<bar[2];x++)if(a[(y*w+x)*4+3]!=0)holes++;
  for(int y=start;y<top;y++)foreach(int x in new[]{0,w-1})if(a[(y*w+x)*4+3]!=255)cornerAlpha++;
  for(int y=start;y<top;y++)for(int x=0;x<w;x++){int i=(y*w+x)*4;if(mask[i+3]==0&&a[i+3]!=255)railHoles++;}
  if(protectedDiff!=0||holes!=0||artDiff!=0||cornerAlpha!=0||railHoles!=0)throw new Exception("Protection failure");Save(a,w,h,output);
  using(var result=new Bitmap(output))using(var crop=result.Clone(new Rectangle(0,Math.Max(0,start-12),Math.Min(w,edge+100),top-start+border*3+12),PixelFormat.Format32bppArgb)){
   using(var enlarged=new Bitmap(crop.Width*3,crop.Height*3))using(var g=Graphics.FromImage(enlarged)){g.InterpolationMode=System.Drawing.Drawing2D.InterpolationMode.NearestNeighbor;g.PixelOffsetMode=System.Drawing.Drawing2D.PixelOffsetMode.Half;g.DrawImage(crop,new Rectangle(0,0,enlarged.Width,enlarged.Height));enlarged.Save(Path.Combine(Path.GetDirectoryName(output),"edge.png"));}}
  Console.WriteLine("PASS "+preset+" changed="+changed+" protectedDiff="+protectedDiff+" openingAlphaPixels="+holes+" artDiff="+artDiff+" railAlphaHoles="+railHoles+" cornerAlphaErrors="+cornerAlpha+" barGoldY="+barGold+" chatGoldY="+gold+" postGoldX="+postGold+" PNGroundtrip=0");
  foreach(int yy in new[]{barGold,barGold+1,gold,gold+1,barEnd+1,barEnd+2})Statistics(a,w,bar[0]+20,bar[2]-20,yy,preset);
  foreach(int xx in new[]{postOuter+4,postOuter+5}){int j=((start-1)*w+xx)*4,k=(start*w+xx)*4;Console.WriteLine("POST "+preset+" x="+xx+" Rprevious="+a[j+2]+" Rrail="+a[k+2]);}
 }}
 public static void Statistics(byte[] a,int w,int left,int right,int y,string preset){string text="MATERIAL "+preset+" y="+y;for(int c=2;c>=0;c--){double sum=0,square=0;for(int x=left;x<right;x++){double v=a[(y*w+x)*4+c];sum+=v;square+=v*v;}int n=right-left;double mean=sum/n; text+=" "+(c==2?"R":c==1?"G":"B")+"mean="+mean.ToString("F2")+" sd="+Math.Sqrt(Math.Max(0,square/n-mean*mean)).ToString("F2");}Console.WriteLine(text);}
public static byte[] ArtMask(int w,int h,string preset,int edge,int rib,string art,string atlas){using(var mask=new Bitmap(w,h,PixelFormat.Format32bppArgb))using(var g=Graphics.FromImage(mask)){
g.InterpolationMode=System.Drawing.Drawing2D.InterpolationMode.HighQualityBicubic;g.PixelOffsetMode=System.Drawing.Drawing2D.PixelOffsetMode.Half;
if(preset=="uhd")using(var src=new Bitmap(art)){g.DrawImage(src,new Rectangle(114,80,314,129),new Rectangle(123,40,1740,714),GraphicsUnit.Pixel);g.TranslateTransform(w,0);g.ScaleTransform(-1,1);g.DrawImage(src,new Rectangle(114,80,314,129),new Rectangle(123,40,1740,714),GraphicsUnit.Pixel);}
else using(var src=new Bitmap(atlas)){int[][] rects=preset=="fhd"?new[]{new[]{49,97,471,387},new[]{552,97,975,387}}:new[]{new[]{245,12,843,229},new[]{932,13,1528,229}};
for(int side=0;side<2;side++){var q=rects[side];using(var piece=src.Clone(new Rectangle(q[0],q[1],q[2]-q[0],q[3]-q[1]),PixelFormat.Format32bppArgb)){for(int yy=0;yy<piece.Height;yy++)for(int xx=0;xx<piece.Width;xx++)if(piece.GetPixel(xx,yy).A<=120)piece.SetPixel(xx,yy,Color.Transparent);int ww=preset=="fhd"?57:190,hh=(int)Math.Round(ww*(double)piece.Height/piece.Width),baseY=rib+(preset=="fhd"?5:8),right=edge+2,x=side==0?right-ww:w-right;g.SetClip(new Rectangle(side==0?0:w-edge-(preset=="fhd"?6:8),0,edge+(preset=="fhd"?6:8),rib+(preset=="fhd"?12:16)));g.DrawImage(piece,new Rectangle(x,baseY-hh,ww,hh),new Rectangle(0,0,piece.Width,piece.Height),GraphicsUnit.Pixel);}}}
return Read(mask);}}
public static byte[] Pixels(string file){using(var b=new Bitmap(file))return Read(b);}
 public static void Piece(byte[] a,byte[] assembled,byte[] coverage,int w,int x,int y,int pw,int ph,int cw,int ch,string path,string template){var t=File.ReadAllBytes(template); if(t[2]!=2||t[16]!=32)throw new Exception("TGA format");
  for(int row=0;row<ph;row++)Buffer.BlockCopy(a,((y+row)*w+x)*4,t,18+((t[17]&32)!=0?row:ch-1-row)*cw*4,pw*4);Directory.CreateDirectory(Path.GetDirectoryName(path));File.WriteAllBytes(path,t);
  var read=File.ReadAllBytes(path);for(int row=0;row<ph;row++)for(int col=0;col<pw;col++){int p=(y+row)*w+x+col;if(coverage[p]++!=0)throw new Exception("Overlap");Buffer.BlockCopy(read,18+((((read[17]&32)!=0?row:ch-1-row)*cw+col)*4),assembled,p*4,4);}
 }
 public static void Verify(byte[] a,byte[] assembled,byte[] coverage){foreach(byte n in coverage)if(n!=1)throw new Exception("Gap");for(int i=0;i<a.Length;i++)if(a[i]!=assembled[i])throw new Exception("TGA reassembly mismatch");}
}
'@
$root=(Resolve-Path "$PSScriptRoot/../../../../..").Path
$geometry=Get-Content -Raw "$PSScriptRoot/../../theme-fidelity-35/98/geometry.json" | ConvertFrom-Json
$appearance=Join-Path $root 'Collection/AddOns/DevilForever_Appearance'
$source=Join-Path $root 'Codex/results/theme-fidelity-35/alliance'
$output=Join-Path $root 'Codex/results/live-themes-36/alliance'
$artFile=(Get-ChildItem 'C:/Users/lksz1/.codex/generated_images/01a293be-61ce-7ad3-9767-15ee8600293c/exec-0120dca5*.png').FullName
$before=Get-FileHash "$source/*/hud.png"
foreach($preset in @('fhd','qhd','uhd')){ $geo=$geometry.$preset;[AllianceFrame]::Compile("$source/$preset/hud.png","$RunDirectory/$preset/hud.png",[int[]]$geo.bar,$geo.top,$geo.edge, $geo.border,$preset,$artFile,"$PSScriptRoot/../../theme-fidelity-35/100/$(if($preset -eq 'fhd'){'compact.png'}else{'medium.png'})") }
$theme='';$preset=$null;$count=0
foreach($line in [IO.File]::ReadAllLines("$appearance/WholeFrames.lua")){
 if($line -match '^  \["([^"]+)"\] = \{'){$theme=$Matches[1]}
 if($theme -ne 'alliance'){continue}
 if($line -match '^    (fhd|qhd|uhd) = \{top = (\d+), bottom = (\d+), width = (\d+),.*pieces = \{'){
  $preset=$Matches[1];$top=[int]$Matches[2];$h=[int]$Matches[3]-$top;$w=[int]$Matches[4];$pixels=[AllianceFrame]::Pixels("$RunDirectory/$preset/hud.png");$assembled=[byte[]]::new($pixels.Length);$coverage=[byte[]]::new($w*$h);$count=0
 }elseif($null -ne $preset -and $line -match '^      \{file = "([^"]+)", x = (\d+), y = (\d+), width = (\d+), height = (\d+), canvas = \{(\d+), (\d+)\}\},'){
  $relative=$Matches[1].Replace('\\','/'); $values=@($Matches[2],$Matches[3],$Matches[4],$Matches[5],$Matches[6],$Matches[7]);$template="$RunDirectory/templates/$relative";[void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($template));$psi=[Diagnostics.ProcessStartInfo]::new('git');$psi.WorkingDirectory=$root;$psi.ArgumentList.Add('show');$psi.ArgumentList.Add("4ddb4aba:Collection/AddOns/DevilForever_Appearance/$relative");$psi.RedirectStandardOutput=$true;$psi.UseShellExecute=$false;$proc=[Diagnostics.Process]::Start($psi);$stream=[IO.File]::Create($template);$proc.StandardOutput.BaseStream.CopyTo($stream);$stream.Dispose();$proc.WaitForExit();if($proc.ExitCode -ne 0){throw 'Baseline TGA read failed'};[AllianceFrame]::Piece($pixels,$assembled,$coverage,$w,[int]$values[0],([int]$values[1]-$top),[int]$values[2],[int]$values[3],[int]$values[4],[int]$values[5],"$RunDirectory/package/$relative","$template");$count++
 }elseif($null -ne $preset -and $line -eq '    }},'){
  [AllianceFrame]::Verify($pixels,$assembled,$coverage);"PASS $preset pieces=$count reassemblyRGBA=0 gaps=0 overlaps=0";$preset=$null
 }
}
$after=Get-FileHash "$source/*/hud.png"
if(Compare-Object $before.Hash $after.Hash){throw 'Original PNG modified'}
foreach($preset in @('fhd','qhd','uhd')){[void][IO.Directory]::CreateDirectory("$output/$preset");Copy-Item -LiteralPath "$RunDirectory/$preset/hud.png" -Destination "$output/$preset/hud.png";Copy-Item -LiteralPath "$RunDirectory/$preset/edge.png" -Destination "$output/$preset/edge.png"}
Get-ChildItem -LiteralPath "$RunDirectory/package/Themes/alliance/Whole" -File -Recurse | ForEach-Object {$rel=[IO.Path]::GetRelativePath("$RunDirectory/package",$_.FullName);Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $appearance $rel)}
'PASS originalPNGhashes=unchanged WholeFrames=unchanged allianceOnly=3'
