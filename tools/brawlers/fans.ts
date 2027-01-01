/**
 * Draws the picture the stands are filled from (see src/three/Crowd.tsx): every brawler of `FANS`, a row each from the
 * bottom up, standing, cheering, clapping, waving and holding their head, each from the front and from aside.
 * Runs in the dev server's page; `node tools/brawlers/fans.cjs` starts it and writes the file.
 */
import * as THREE from 'three'
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js'
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js'
import { bringToLife, rigOf } from '/src/three/brawlerRig'

const POSES = ['idle', 'fists', 'clap', 'wave', 'head'] as const
const FIGURE = 1.5
const FEET = 0.04
const QUARTER = 0.5

/** Pictures of one brawler as PNG data URLs: each pose turned by its angle; `tall`: how many units of height they show. */
export async function pictures(url: string, w: number, h: number, shots: [string, number][], tall = 2, fill = FIGURE, feet = FEET) {
  const loader = new GLTFLoader()
  loader.setMeshoptDecoder(MeshoptDecoder)
  const body = (await loader.loadAsync(url)).scene
  const gl = new THREE.WebGLRenderer({ alpha: true, antialias: true, preserveDrawingBuffer: true })
  gl.setSize(w, h, false)
  gl.setClearColor('#000000', 0)
  const scene = new THREE.Scene()
  scene.add(new THREE.AmbientLight('#ffffff', 0.75), new THREE.HemisphereLight('#c9d4ff', '#3a3040', 0.55))
  const key = new THREE.DirectionalLight('#ffffff', 1.8)
  key.position.set(2, 4, 6)
  scene.add(key)
  bringToLife(body, '#ffffff')
  rigOf(body).snap('idle')
  body.updateMatrixWorld(true)
  const box = new THREE.Box3().setFromObject(body)
  const mid = box.getCenter(new THREE.Vector3())
  const holder = new THREE.Group()
  holder.scale.setScalar(fill / (box.max.y - box.min.y))
  holder.position.set(0, feet, 0)
  body.position.set(-mid.x, -box.min.y, -mid.z)
  holder.add(body)
  scene.add(holder)
  const half = (tall / 2) * (w / h)
  const camera = new THREE.OrthographicCamera(-half, half, tall, 0, 0.1, 100)
  camera.position.set(0, 0, 50)
  // (the pictures of its skin may still be on their way to the card)
  gl.render(scene, camera)
  await new Promise((r) => setTimeout(r, 1500))
  const out: string[] = []
  for (const [pose, yaw] of shots) {
    rigOf(body).snap(pose as Parameters<ReturnType<typeof rigOf>['snap']>[0])
    holder.rotation.y = yaw
    gl.render(scene, camera)
    out.push(gl.domElement.toDataURL('image/png'))
  }
  gl.dispose()
  return out
}

/** One brawler's row for the stands, `w` × 2`w` a cell, drawn at `over` times that size. */
export const row = (url: string, w: number, over: number) => pictures(url, w * over, w * 2 * over, POSES.flatMap((p): [string, number][] => [[p, 0], [p, QUARTER]]))
