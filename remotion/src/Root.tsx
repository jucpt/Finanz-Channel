import React from 'react';
import {Composition, CalculateMetadataFunction} from 'remotion';
import {Episode} from './Episode';
import {EpisodeProps} from './types';
import demo from './demo.json';

const calc: CalculateMetadataFunction<EpisodeProps> = ({props}) => ({durationInFrames: Math.max(1, props.durationInFrames), fps: props.fps ?? 30});

export const Root: React.FC = () => (
  <>
    <Composition id="Short" component={Episode} width={1080} height={1920} fps={30} durationInFrames={300} defaultProps={{...(demo as any), format: 'short'}} calculateMetadata={calc} />
    <Composition id="Long" component={Episode} width={1920} height={1080} fps={30} durationInFrames={300} defaultProps={{...(demo as any), format: 'long'}} calculateMetadata={calc} />
  </>
);
