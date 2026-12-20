$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type -ReferencedAssemblies (@("System.Drawing.Common","System.Drawing.Primitives") + @(Get-ChildItem -LiteralPath $PSHOME -Filter "System.Private.Windows*.dll" | ForEach-Object FullName)) -TypeDefinition @"
using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
public static class Base98Pixels {
  public static byte[] ReadTga(string path, int cw, int ch) {
    byte[] b = File.ReadAllBytes(path);
    if(b.Length<18 || b[1]!=0 || b[2]!=2 || b[16]!=32 || (b[17]&15)!=8 || (b[17]&192)!=0) throw new Exception("TGA format: "+path);
    int w=b[12]+256*b[13], h=b[14]+256*b[15], start=18+b[0];
    if(w!=cw || h!=ch || b.Length<start+w*h*4) throw new Exception("TGA canvas: "+path);
    byte[] pixels=new byte[w*h*4];
    for(int y=0;y<h;y++) for(int x=0;x<w;x++) {
      int sy=(b[17]&32)!=0?y:h-1-y, sx=(b[17]&16)!=0?w-1-x:x;
      Buffer.BlockCopy(b,start+(sy*w+sx)*4,pixels,(y*w+x)*4,4);
    }
    return pixels;
  }
  public static void Place(byte[] target, byte[] coverage, int w, int h, byte[] src, int cw, int ch, int x, int y, int pw, int ph) {
    if(x<0 || y<0 || pw<1 || ph<1 || pw>cw || ph>ch || x+pw>w || y+ph>h) throw new Exception("Piece bounds");
    for(int row=0;row<ph;row++) {
      for(int col=0;col<pw;col++) { int i=(y+row)*w+x+col; if(coverage[i]!=0) throw new Exception("Overlap"); coverage[i]=1; }
      Buffer.BlockCopy(src,row*cw*4,target,((y+row)*w+x)*4,pw*4);
    }
  }
  public static void SaveAndVerify(string path, byte[] pixels, byte[] coverage, int w, int h) {
    foreach(byte c in coverage) if(c!=1) throw new Exception("Uncovered pixel");
    using(Bitmap bm=new Bitmap(w,h,PixelFormat.Format32bppArgb)) {
      BitmapData d=bm.LockBits(new Rectangle(0,0,w,h),ImageLockMode.WriteOnly,PixelFormat.Format32bppArgb);
      try { for(int y=0;y<h;y++) Marshal.Copy(pixels,y*w*4,IntPtr.Add(d.Scan0,y*d.Stride),w*4); } finally { bm.UnlockBits(d); }
      bm.Save(path,ImageFormat.Png);
    }
    using(Bitmap bm=new Bitmap(path)) {
      if(bm.Width!=w || bm.Height!=h) throw new Exception("PNG size");
      BitmapData d=bm.LockBits(new Rectangle(0,0,w,h),ImageLockMode.ReadOnly,PixelFormat.Format32bppArgb);
      try { byte[] row=new byte[w*4]; for(int y=0;y<h;y++) { Marshal.Copy(IntPtr.Add(d.Scan0,y*d.Stride),row,0,row.Length); for(int x=0;x<row.Length;x++) if(row[x]!=pixels[y*w*4+x]) throw new Exception("PNG byte mismatch"); } } finally { bm.UnlockBits(d); }
    }
  }
}
"@
$sourceRoot='C:/Program Files (x86)/World of Warcraft/_forever_/Interface/AddOns/DevilForever_Appearance'
$dest=Join-Path $PSScriptRoot 'base'
if(Test-Path -LiteralPath $dest){throw 'Output directory already exists; use a new run path.'}
[void][IO.Directory]::CreateDirectory($dest)
$allowed=@('devil','human','gnome','nightelf','skyborne','skyborne-horde','horde','orc','tauren','dwarf','undead')
$records=[Collections.Generic.List[string]]::new()
$theme=''; $unit=$null; $pieces=0
foreach($line in [IO.File]::ReadAllLines((Join-Path $sourceRoot 'WholeFrames.lua'))) {
 if($line -match '^  \["([^"]+)"\] = \{') { $theme=$Matches[1]; continue }
 if($line -match '^    (fhd|qhd|uhd) = \{top = (\d+), bottom = (\d+), width = (\d+),.*pieces = \{') {
   if($theme -notin $allowed){$unit=$null;continue}
   $unit=$Matches[1]; $top=[int]$Matches[2]; $height=[int]$Matches[3]-$top; $width=[int]$Matches[4]
   $pixels=[byte[]]::new($width*$height*4); $coverage=[byte[]]::new($width*$height); $pieces=0
   continue
 }
 if($null -ne $unit -and $line -match '^      \{file = "([^"]+)", x = (\d+), y = (\d+), width = (\d+), height = (\d+), canvas = \{(\d+), (\d+)\}\},') {
   $relative=$Matches[1].Replace('\\','\'); $x=[int]$Matches[2]; $y=[int]$Matches[3]-$top; $pw=[int]$Matches[4]; $ph=[int]$Matches[5]; $cw=[int]$Matches[6]; $ch=[int]$Matches[7]
   $src=[Base98Pixels]::ReadTga((Join-Path $sourceRoot $relative),$cw,$ch)
   [Base98Pixels]::Place($pixels,$coverage,$width,$height,$src,$cw,$ch,$x,$y,$pw,$ph)
   $pieces++; continue
 }
 if($null -ne $unit -and $line -eq '    }},') {
   $name="$theme-$unit.png"
   [Base98Pixels]::SaveAndVerify((Join-Path $dest $name),$pixels,$coverage,$width,$height)
   $record="| $name | ${width}×${height} | $pieces | 0 | 0 | 0 |"
   $records.Add($record); Write-Output $record; $unit=$null
 }
}
if($records.Count -ne 33){throw "Expected 33 outputs, got $($records.Count)"}
Add-Content -LiteralPath (Join-Path $PSScriptRoot 'work_log.md') -Encoding utf8 -Value (@("`n## 실행 결과 · 자체검수 1회","명령: pwsh -NoProfile -File convert-base.ps1","PowerShell Add-Type C# Bitmap.LockBits로 비압축 TGA BGRA를 그대로 배치. PNG 저장 후 재개방하여 색상·알파 전체 바이트 대조. Coverage 배열로 각 픽셀 1회 배치 검사.","| 파일 | 유효 크기 | 조각 수 | 빈틈 픽셀 | 겹침 픽셀 | RGBA 불일치 |","|---|---|---:|---:|---:|---:|")+$records.ToArray()+@("33개 모두 PASS. 입력 파일에는 쓰기를 수행하지 않았다. dwarf/undead 6장은 이전 틀 참고용이며 최신 확정 그림이 아니다. 게임 실행·시각 품질 판단은 이 기계 변환 범위 밖이다."))
