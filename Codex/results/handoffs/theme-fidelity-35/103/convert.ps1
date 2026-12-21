param([Parameter(Mandatory)][string]$CacheRoot)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$library = Join-Path "$env:USERPROFILE/AppData/Local" 'Programs/Python/Python312/Lib/site-packages/torchvision/libwebp.dll'
if (!(Test-Path -LiteralPath $library)) { throw 'A local libwebp encoder is required.' }
$env:PATH = [IO.Path]::GetDirectoryName($library)+';'+$env:PATH
Add-Type -ReferencedAssemblies (@('System.Drawing.Common','System.Drawing.Primitives') + @(Get-ChildItem -LiteralPath $PSHOME -Filter 'System.Private.Windows*.dll' | ForEach-Object FullName)) -TypeDefinition @"
using System;
using System.IO;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
public static class WebPreview {
 [DllImport(@"$library", CallingConvention=CallingConvention.Cdecl)]
 static extern UIntPtr WebPEncodeBGRA(IntPtr input,int w,int h,int stride,float quality,out IntPtr data);
 [DllImport(@"$library", CallingConvention=CallingConvention.Cdecl)]
 static extern UIntPtr WebPEncodeLosslessBGRA(IntPtr input,int w,int h,int stride,out IntPtr data);
 [DllImport(@"$library", CallingConvention=CallingConvention.Cdecl)]
 static extern void WebPFree(IntPtr data);
 public static void Encode(string source,string target,bool exact) {
  if(File.Exists(target))throw new IOException(target);
  using(var img=new Bitmap(source)) {
   var lockInfo=img.LockBits(new Rectangle(0,0,img.Width,img.Height),ImageLockMode.ReadOnly,PixelFormat.Format32bppArgb);
   IntPtr raw=IntPtr.Zero;
   try {
    var n=exact ? WebPEncodeLosslessBGRA(lockInfo.Scan0,img.Width,img.Height,lockInfo.Stride,out raw):
                  WebPEncodeBGRA(lockInfo.Scan0,img.Width,img.Height,lockInfo.Stride,92f,out raw);
    int len=checked((int)n.ToUInt64());
    if(len<=0||raw==IntPtr.Zero) throw new IOException("Encoding failed");
    var bytes=new byte[len]; Marshal.Copy(raw,bytes,0,len);
    Directory.CreateDirectory(Path.GetDirectoryName(target));
    File.WriteAllBytes(target,bytes);
   } finally { if(raw!=IntPtr.Zero)WebPFree(raw);img.UnlockBits(lockInfo); }
  }
 }
}
"@
$folder=(Resolve-Path "$PSScriptRoot/../../../theme-fidelity-35").Path
$changed='horde/uhd','horde/qhd','horde/fhd','orc/fhd','tauren/fhd','tauren/qhd','tauren/uhd','alliance/uhd'
$files=Get-ChildItem -LiteralPath $folder -Recurse -File | Where-Object {$_.Name -in 'before.png','preview.png','meter.png','chat.png','ends.png'}
foreach($file in $files){
 $rel=[IO.Path]::GetRelativePath($folder,$file.FullName).Replace('\','/').Replace('.png','.webp')
 if($file.Name -eq 'ends.png' -and $rel.Replace('/ends.webp','') -notin $changed){continue}
 if($file.Name -eq 'before.png' -and $rel.Replace('/before.webp','') -notin $changed){continue}
 [WebPreview]::Encode($file.FullName,"$CacheRoot/small/$rel",$false)
 [WebPreview]::Encode($file.FullName,"$CacheRoot/exact/$rel",$true)
}
foreach($name in 'small','exact'){ Get-ChildItem -LiteralPath "$CacheRoot/$name" -Recurse -File | Measure-Object -Sum Length | Select-Object Count,Sum }

