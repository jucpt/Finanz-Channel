import React from 'react';
import {Composition, AbsoluteFill, useCurrentFrame, interpolate} from 'remotion';
const T: React.FC = () => {const f=useCurrentFrame(); const v=Math.round(interpolate(f,[0,80],[0,10000],{extrapolateRight:'clamp'}));
return <AbsoluteFill style={{background:'#0b1020',color:'#fff',justifyContent:'center',alignItems:'center',fontSize:120,fontFamily:'sans-serif'}}>{v.toLocaleString('de-DE')} €<div style={{position:'absolute',bottom:100,height:20,width:`${f/90*100}%`,left:0,background:'#22c55e'}}/></AbsoluteFill>;};
export const Root: React.FC = () => <>
<Composition id="TestV" component={T} durationInFrames={450} fps={30} width={1080} height={1920}/>
<Composition id="TestH" component={T} durationInFrames={90} fps={30} width={1920} height={1080}/>
</>;
