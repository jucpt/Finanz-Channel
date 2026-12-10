import React from 'react';
import {Composition, CalculateMetadataFunction} from 'remotion';
import {Episode} from './Episode';
import {EpisodeProps} from './types';
import demo from './demo.json';
import {Cover, Thumb, Profile, Banner} from './Covers';

const calc: CalculateMetadataFunction<EpisodeProps> = ({props}) => ({durationInFrames: Math.max(1, props.durationInFrames), fps: props.fps ?? 30});

export const Root: React.FC = () => (
  <>
    <Composition id="Short" component={Episode} width={1080} height={1920} fps={30} durationInFrames={300} defaultProps={{...(demo as any), format: 'short'}} calculateMetadata={calc} />
    <Composition id="Long" component={Episode} width={1920} height={1080} fps={30} durationInFrames={300} defaultProps={{...(demo as any), format: 'long'}} calculateMetadata={calc} />
    <Composition id="Cover" component={Cover} width={1080} height={1920} fps={30} durationInFrames={1} defaultProps={{series: 'wasserfall', title: 'Titel', big: '0 €'} as any} />
    <Composition id="Thumb" component={Thumb} width={1920} height={1080} fps={30} durationInFrames={1} defaultProps={{series: 'wasserfall', title: 'Titel'} as any} />
    <Composition id="Profile" component={Profile} width={800} height={800} fps={30} durationInFrames={1} />
    <Composition id="Banner" component={Banner} width={2560} height={1440} fps={30} durationInFrames={1} />
  </>
);
