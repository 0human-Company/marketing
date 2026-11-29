---
repo: "mrdoob/three.js"
url: "https://github.com/mrdoob/three.js"
description: "JavaScript 3D Library."
commit: "064d0510baa2"
source_items: [3, 5, 26]
---

<a id="repo-mrdoob-threejs"></a>

# mrdoob/three.js

- **URL:** https://github.com/mrdoob/three.js
- **Description:** JavaScript 3D Library.
- **Linked from:** [item 3](../../items/08-design-ui/003-list-of-12-github-repos-that-give-fable-5-2-a-designer-s.md) — List of 12 GitHub repos that give Fable 5.2 "a designer's eye" (taste, logos, pixel art, math, games, video); ; [item 5](../../items/07-video-motion-creative/005-list-of-16-github-repos-that-make-fable-5-2-animations-look.md) — List of 16 GitHub repos that make Fable 5.2 animations look expensive (skills, motion, promos, dubbing, export; [item 26](../../items/07-video-motion-creative/026-10-open-source-repos-for-image-3d-mesh-animated-scene-mp4.md) — 10 open-source repos for image → 3D mesh → animated scene → MP4 with Grok Bot + Jev; quotes his Article "How T
- **Fetched at commit:** `064d0510baa2` (2026-11-29T12:39:47+01:00)

##### README (README.md)

###### three.js

[![NPM Package][npm]][npm-url]
[![Build Size][build-size]][build-size-url]
[![NPM Downloads][npm-downloads]][npmtrends-url]
[![jsDelivr Downloads][jsdelivr-downloads]][jsdelivr-url]
[![Discord][discord]][discord-url]

###### JavaScript 3D library

The aim of the project is to create an easy-to-use, lightweight, cross-browser, general-purpose 3D library. The current builds only include WebGL and WebGPU renderers but SVG and CSS3D renderers are also available as addons.

[Examples](https://threejs.org/examples/) &mdash;
[Docs](https://threejs.org/docs/) &mdash;
[Manual](https://threejs.org/manual/) &mdash;
[Wiki](https://github.com/mrdoob/three.js/wiki) &mdash;
[Migrating](https://github.com/mrdoob/three.js/wiki/Migration-Guide) &mdash;
[Questions](https://stackoverflow.com/questions/tagged/three.js) &mdash;
[Forum](https://discourse.threejs.org/) &mdash;
[Discord](https://discord.gg/56GBJwAnUS)

###### Usage

This code creates a scene, a camera, and a geometric cube, and it adds the cube to the scene. It then creates a `WebGL` renderer for the scene and camera, and it adds that viewport to the `document.body` element. Finally, it animates the cube within the scene for the camera.

```javascript
import * as THREE from 'three';

const width = window.innerWidth, height = window.innerHeight;

// init

const camera = new THREE.PerspectiveCamera( 70, width / height, 0.01, 10 );
camera.position.z = 1;

const scene = new THREE.Scene();

const geometry = new THREE.BoxGeometry( 0.2, 0.2, 0.2 );
const material = new THREE.MeshNormalMaterial();

const mesh = new THREE.Mesh( geometry, material );
scene.add( mesh );

const renderer = new THREE.WebGLRenderer( { antialias: true } );
renderer.setSize( width, height );
renderer.setAnimationLoop( animate );
document.body.appendChild( renderer.domElement );

// animation

function animate( time ) {

	mesh.rotation.x = time / 2000;
	mesh.rotation.y = time / 1000;

	renderer.render( scene, camera );

}
```

If everything goes well, you should see [this](https://jsfiddle.net/w43x5Lgh/).

###### Cloning this repository

Cloning the repo with all its history results in a ~2 GB download. If you don't need the whole history you can use the `depth` parameter to significantly reduce download size.

```sh
git clone --depth=1 https://github.com/mrdoob/three.js.git
```

###### Change log

[Releases](https://github.com/mrdoob/three.js/releases)


[npm]: https://img.shields.io/npm/v/three
[npm-url]: https://www.npmjs.com/package/three
[build-size]: https://badgen.net/bundlephobia/minzip/three
[build-size-url]: https://bundlephobia.com/result?p=three
[npm-downloads]: https://img.shields.io/npm/dw/three
[npmtrends-url]: https://www.npmtrends.com/three
[jsdelivr-downloads]: https://data.jsdelivr.com/v1/package/npm/three/badge?style=rounded
[jsdelivr-url]: https://www.jsdelivr.com/package/npm/three
[discord]: https://img.shields.io/discord/685241246557667386
[discord-url]: https://discord.gg/56GBJwAnUS


---

Linked from: [#3](../../items/08-design-ui/003-list-of-12-github-repos-that-give-fable-5-2-a-designer-s.md), [#5](../../items/07-video-motion-creative/005-list-of-16-github-repos-that-make-fable-5-2-animations-look.md), [#26](../../items/07-video-motion-creative/026-10-open-source-repos-for-image-3d-mesh-animated-scene-mp4.md) · [← All repos](../README.md)
