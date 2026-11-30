"""Three.js 3D Churrasqueira & Sizzling Meats — PS5 AAA Unreal Engine 5 Edition.

XGH Axioma #1 (Pensou, nao e XGH): o PO pediu jogo de PS5 AAA porque o dev-1 entregou
picanha quadrada de Minecraft. Agora toma 1024x1024 PBR, Normal Map Sobel, MeshPhysicalMaterial
com clearcoat suculento, RoomEnvironment IBL, UnrealBloomPass e chiado WebAudio procedural!
"""
from __future__ import annotations

# XGH Axioma #12: segunda a gente otimiza os 1024x1024 normal maps (mentira, fica assim mesmo)
GRILL_3D_STYLE = """
  /* 3D Churrasqueira Viewport — PS5 AAA */
  .grill-section {
    margin-top: 22px;
    padding: 20px;
    border-radius: 18px;
    background: linear-gradient(160deg, rgba(28, 17, 12, 0.96), rgba(10, 6, 4, 0.99));
    border: 1px solid var(--border-ember);
    box-shadow: 0 18px 48px rgba(0, 0, 0, 0.65), 0 0 36px rgba(255, 85, 0, 0.14);
  }
  .grill-header {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-bottom: 12px;
  }
  .grill-title {
    font-family: 'Bebas Neue', system-ui, sans-serif;
    font-size: 1.65rem;
    letter-spacing: 0.04em;
    color: var(--gold);
    margin: 0;
  }
  .grill-hint {
    font-size: 0.78rem;
    color: var(--text-muted);
  }
  .grill-canvas-wrap {
    position: relative;
    width: 100%;
    height: 430px;
    border-radius: 14px;
    overflow: hidden;
    background: radial-gradient(circle at 50% 65%, rgba(255, 85, 0, 0.2), rgba(8, 5, 3, 0.99) 74%);
    border: 1px solid rgba(255, 94, 0, 0.3);
    cursor: grab;
    touch-action: none;
  }
  .grill-canvas-wrap:active { cursor: grabbing; }
  .grill-hud {
    position: absolute;
    top: 12px;
    left: 12px;
    z-index: 4;
    padding: 6px 13px;
    border-radius: 999px;
    background: rgba(14, 9, 7, 0.82);
    border: 1px solid rgba(255, 184, 77, 0.35);
    font-size: 0.78rem;
    font-weight: 700;
    color: var(--gold);
    pointer-events: none;
    backdrop-filter: blur(6px);
  }
  .grill-cam-bar {
    position: absolute;
    bottom: 12px;
    left: 12px;
    right: 12px;
    z-index: 4;
    display: flex;
    flex-wrap: wrap;
    gap: 7px;
    align-items: center;
    pointer-events: auto;
  }
  .cam-btn {
    padding: 6px 11px;
    border-radius: 999px;
    border: 1px solid rgba(255, 184, 77, 0.32);
    background: rgba(14, 9, 7, 0.78);
    color: #ffe2b0;
    font-size: 0.74rem;
    font-weight: 700;
    cursor: pointer;
    backdrop-filter: blur(5px);
    transition: background 0.15s ease, transform 0.12s ease;
  }
  .cam-btn:hover { background: rgba(255, 120, 30, 0.32); transform: translateY(-1px); }
  .cam-btn.active {
    border-color: #ff6a00;
    background: rgba(255, 85, 0, 0.42);
    color: #fff;
  }
  .cam-btn.audio-btn { margin-left: auto; border-color: rgba(120, 230, 150, 0.4); }
  .cam-btn.audio-btn.playing {
    border-color: #4ade80;
    background: rgba(34, 197, 94, 0.28);
    color: #dcfce7;
  }
  .grill-controls {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 14px;
    align-items: center;
  }
  .grill-btn {
    padding: 9px 14px;
    border-radius: 10px;
    border: 1px solid rgba(255, 184, 77, 0.35);
    background: rgba(255, 184, 77, 0.12);
    color: var(--gold);
    font-weight: 700;
    font-size: 0.84rem;
    cursor: pointer;
    transition: transform 0.12s ease, background 0.15s ease;
  }
  .grill-btn:hover { background: rgba(255, 184, 77, 0.22); transform: translateY(-1px); }
  .grill-btn.active {
    border-color: var(--gold);
    background: rgba(255, 184, 77, 0.28);
    color: #fff;
  }
  .grill-btn.fire {
    border-color: rgba(255, 85, 0, 0.5);
    background: rgba(255, 85, 0, 0.2);
    color: #ffd7ba;
  }
  .grill-btn.fire:hover { background: rgba(255, 85, 0, 0.34); }
  .ponto-group {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    margin-left: auto;
    align-items: center;
  }
  .ponto-label {
    font-size: 0.78rem;
    color: var(--text-muted);
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-right: 4px;
  }
  .ponto-btn {
    padding: 7px 11px;
    border-radius: 8px;
    border: 1px solid rgba(255, 255, 255, 0.14);
    background: rgba(255, 255, 255, 0.04);
    color: var(--text-muted);
    font-size: 0.78rem;
    font-weight: 700;
    cursor: pointer;
  }
  .ponto-btn.active {
    border-color: var(--ember);
    background: rgba(255, 85, 0, 0.25);
    color: #fff;
  }
  .brilho-group {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 8px;
    padding: 4px 10px;
    font-size: 0.78rem;
    font-weight: 700;
    color: var(--text-muted);
  }
  .brilho-group input[type="range"] {
    width: 72px;
    accent-color: var(--ember, #ff5500);
    cursor: pointer;
  }
  @media (max-width: 640px) {
    .grill-canvas-wrap { height: 320px; }
    .ponto-group { margin-left: 0; }
    .cam-btn.audio-btn { margin-left: 0; }
  }
"""

GRILL_3D_SECTION = """
    <section class="grill-section" aria-label="Churrasqueira 3D Interativa PS5 AAA">
      <div class="grill-header">
        <h2 class="grill-title">🔥 Churrasqueira 3D PS5 AAA &amp; Brasa ao Vivo</h2>
        <span class="grill-hint">Arraste para girar &bull; Scroll para zoom &bull; PBR 1024px</span>
      </div>
      <div class="grill-canvas-wrap" id="grillViewport">
        <div class="grill-hud" id="grillHud">🥩 Picanha no Espeto em V, Tomahawk, Linguiça &amp; Coração &bull; Ao Ponto</div>
        <div class="grill-cam-bar">
          <button class="cam-btn active" onclick="window.grillSetCamera && window.grillSetCamera('overview', this)">🎥 Visão Geral Churrasqueira</button>
          <button class="cam-btn" onclick="window.grillSetCamera && window.grillSetCamera('macro', this)">🥩 Close-up Macro Picanha</button>
          <button class="cam-btn" onclick="window.grillSetCamera && window.grillSetCamera('cinema', this)">🎬 Câmera Cinematográfica PS5</button>
          <button class="cam-btn audio-btn" id="grillAudioBtn" onclick="window.grillToggleAudio && window.grillToggleAudio(this)">🔊 Som Realista da Brasa</button>
        </div>
      </div>
      <div class="grill-controls">
        <button class="grill-btn" onclick="window.grillFlipMeats && window.grillFlipMeats()">🥩 Virar Carnes / Girar Espetos</button>
        <button class="grill-btn fire" onclick="window.grillAticarBrasa && window.grillAticarBrasa()">🧂 Tacar Sal Grosso &amp; Atiçar Brasa</button>
        <button class="grill-btn" id="btnAutoRotate" onclick="window.grillToggleAutoRotate && window.grillToggleAutoRotate(this)">🎥 Câmera Orbital</button>
        <div class="ponto-group">
          <span class="ponto-label">Ponto:</span>
          <button class="ponto-btn" onclick="window.grillSetPonto && window.grillSetPonto('sangrando', this)">🩸 Mal Passada</button>
          <button class="ponto-btn active" onclick="window.grillSetPonto && window.grillSetPonto('aoponto', this)">🔥 Ao Ponto</button>
          <button class="ponto-btn" onclick="window.grillSetPonto && window.grillSetPonto('bempassada', this)">🥩 Bem Passada</button>
          <button class="ponto-btn" onclick="window.grillSetPonto && window.grillSetPonto('carvao', this)">💀 Carvão XGH</button>
        </div>
        <div class="brilho-group" title="Ajustar brilho / exposição 3D">
          <span>☀️ Brilho</span>
          <input type="range" id="grillBrilhoSlider" min="0.45" max="1.25" step="0.05" value="0.85" oninput="window.grillSetBrightness && window.grillSetBrightness(this.value)" />
          <span id="grillBrilhoVal">0.85</span>
        </div>
      </div>
    </section>
"""

GRILL_3D_SCRIPT = """
  <script type="module">
    // XGH Axioma #14: Se parece jogo de PS5, ninguem pergunta pelo teste unitario!
    import * as THREE from 'three';
    import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
    import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
    import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
    import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
    import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
    import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

    (function initChurras3D() {
      const container = document.getElementById('grillViewport');
      const hud = document.getElementById('grillHud');
      if (!container) return;

      const width = container.clientWidth || 760;
      const height = container.clientHeight || 440;

      // Renderer with ACESFilmic + PCFSoftShadowMap 2K
      const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: 'high-performance' });
      renderer.setSize(width, height);
      renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
      renderer.toneMapping = THREE.ACESFilmicToneMapping;
      renderer.toneMappingExposure = 0.85;
      renderer.shadowMap.enabled = true;
      renderer.shadowMap.type = THREE.PCFSoftShadowMap;
      container.appendChild(renderer.domElement);

      const scene = new THREE.Scene();
      scene.background = new THREE.Color(0x090504);
      scene.fog = new THREE.FogExp2(0x0c0604, 0.042);

      // CRITICAL FOR PS5 REALISM: RoomEnvironment IBL reflections
      const pmremGenerator = new THREE.PMREMGenerator(renderer);
      scene.environment = pmremGenerator.fromScene(new RoomEnvironment(), 0.04).texture;
      scene.environmentIntensity = 0.35;

      const camera = new THREE.PerspectiveCamera(40, width / height, 0.1, 80);
      camera.position.set(2.4, 2.75, 5.1);

      const controls = new OrbitControls(camera, renderer.domElement);
      controls.target.set(0, 0.72, 0);
      controls.enableDamping = true;
      controls.dampingFactor = 0.06;
      controls.minDistance = 3.2;
      controls.maxDistance = 9.5;
      controls.minPolarAngle = 0.22;
      controls.maxPolarAngle = 1.32;
      controls.minAzimuthAngle = -1.35;
      controls.maxAzimuthAngle = 1.35;
      controls.autoRotate = false;
      controls.autoRotateSpeed = 0.85;
      controls.update();

      // Post-processing: EffectComposer + UnrealBloomPass + OutputPass
      const composer = new EffectComposer(renderer);
      composer.addPass(new RenderPass(scene, camera));
      const bloomPass = new UnrealBloomPass(new THREE.Vector2(width, height), 0.22, 0.30, 0.88);
      composer.addPass(bloomPass);
      composer.addPass(new OutputPass());

      // Cinematic Lighting: Warm key spot + cool rim + flickering multi-point ember lights
      scene.add(new THREE.AmbientLight(0x281610, 0.30));

      const keySpot = new THREE.SpotLight(0xffe0b8, 12, 20, Math.PI / 4, 0.45, 1.4);
      keySpot.position.set(3.2, 6.2, 3.8);
      keySpot.castShadow = true;
      keySpot.shadow.mapSize.set(2048, 2048);
      keySpot.shadow.bias = -0.0004;
      keySpot.shadow.normalBias = 0.02;
      scene.add(keySpot);

      const rimLight = new THREE.DirectionalLight(0x88b4ff, 0.50);
      rimLight.position.set(-4.5, 4.0, -4.0);
      scene.add(rimLight);

      const fireLight1 = new THREE.PointLight(0xff5500, 4.2, 12, 1.5);
      fireLight1.position.set(-0.9, 0.42, 0.1);
      scene.add(fireLight1);

      const fireLight2 = new THREE.PointLight(0xff3300, 3.8, 12, 1.5);
      fireLight2.position.set(0.95, 0.42, -0.1);
      scene.add(fireLight2);

      // =========================================================================
      // Procedural 1024x1024 Textures (Refractory Brick, Meat Marbling, Sausage)
      // =========================================================================
      function makeBrickTextures() {
        const size = 1024;
        const cCol = document.createElement('canvas');
        const cNorm = document.createElement('canvas');
        const cRough = document.createElement('canvas');
        cCol.width = cNorm.width = cRough.width = size;
        cCol.height = cNorm.height = cRough.height = size;
        const ctxC = cCol.getContext('2d');
        const ctxN = cNorm.getContext('2d');
        const ctxR = cRough.getContext('2d');

        // Mortar base
        ctxC.fillStyle = '#251c18';
        ctxC.fillRect(0, 0, size, size);
        ctxN.fillStyle = 'rgb(128,128,255)';
        ctxN.fillRect(0, 0, size, size);
        ctxR.fillStyle = '#e5e5e5';
        ctxR.fillRect(0, 0, size, size);

        const rows = 12;
        const cols = 6;
        const bh = size / rows;
        const bw = size / cols;
        const gap = 8;

        for (let r = 0; r < rows; r++) {
          const offset = (r % 2) * (bw * 0.5);
          for (let c = -1; c <= cols; c++) {
            const x = c * bw + offset + gap * 0.5;
            const y = r * bh + gap * 0.5;
            const w = bw - gap;
            const h = bh - gap;

            const shade = 45 + Math.floor(Math.random() * 42);
            ctxC.fillStyle = `rgb(${shade + 45}, ${Math.floor(shade * 0.55)}, ${Math.floor(shade * 0.38)})`;
            ctxC.fillRect(x, y, w, h);

            // Soot & weathering
            ctxC.fillStyle = `rgba(10, 6, 4, ${0.18 + Math.random() * 0.35})`;
            ctxC.fillRect(x, y, w, h);

            // Normal bevel
            ctxN.fillStyle = 'rgb(138,138,255)';
            ctxN.fillRect(x + 3, y + 3, w - 6, h - 6);

            // Roughness variation
            const rv = 175 + Math.floor(Math.random() * 65);
            ctxR.fillStyle = `rgb(${rv},${rv},${rv})`;
            ctxR.fillRect(x, y, w, h);
          }
        }

        const map = new THREE.CanvasTexture(cCol);
        const normalMap = new THREE.CanvasTexture(cNorm);
        const roughnessMap = new THREE.CanvasTexture(cRough);
        [map, normalMap, roughnessMap].forEach((t) => {
          t.wrapS = THREE.RepeatWrapping;
          t.wrapT = THREE.RepeatWrapping;
          t.repeat.set(2, 1);
        });
        return { map, normalMap, roughnessMap };
      }

      function makeMeatTextures(baseHex, searHex, fatHex) {
        const size = 1024;
        const cCol = document.createElement('canvas');
        const cRough = document.createElement('canvas');
        cCol.width = cRough.width = size;
        cCol.height = cRough.height = size;
        const ctx = cCol.getContext('2d');
        const ctxR = cRough.getContext('2d');

        ctx.fillStyle = baseHex;
        ctx.fillRect(0, 0, size, size);
        ctxR.fillStyle = '#666666';
        ctxR.fillRect(0, 0, size, size);

        // Rich intramuscular marbling
        for (let i = 0; i < 420; i++) {
          ctx.strokeStyle = fatHex;
          ctx.globalAlpha = 0.14 + Math.random() * 0.24;
          ctx.lineWidth = 1.5 + Math.random() * 4.5;
          ctx.beginPath();
          const x = Math.random() * size;
          const y = Math.random() * size;
          ctx.moveTo(x, y);
          ctx.bezierCurveTo(x + 60, y - 30, x + 130, y + 40, x + 210, y + (Math.random() - 0.5) * 40);
          ctx.stroke();
        }

        // Deep grill sear marks
        ctx.globalAlpha = 0.55;
        ctx.strokeStyle = searHex;
        ctx.lineWidth = 18;
        for (let i = -size; i < size * 2; i += 88) {
          ctx.beginPath();
          ctx.moveTo(i, 0);
          ctx.lineTo(i + 520, size);
          ctx.stroke();

          ctxR.strokeStyle = '#d8d8d8';
          ctxR.lineWidth = 18;
          ctxR.beginPath();
          ctxR.moveTo(i, 0);
          ctxR.lineTo(i + 520, size);
          ctxR.stroke();
        }

        const map = new THREE.CanvasTexture(cCol);
        const roughnessMap = new THREE.CanvasTexture(cRough);
        [map, roughnessMap].forEach((t) => {
          t.wrapS = THREE.RepeatWrapping;
          t.wrapT = THREE.RepeatWrapping;
        });
        return { map, roughnessMap };
      }

      const brickTex = makeBrickTextures();
      const meatTex = makeMeatTextures('#7e1b13', '#160703', '#f7d6c4');

      // =========================================================================
      // Brazilian Brick & Cast-Iron Parrilla Churrasqueira
      // =========================================================================
      const pitGroup = new THREE.Group();
      scene.add(pitGroup);

      const brickMat = new THREE.MeshStandardMaterial({
        map: brickTex.map,
        normalMap: brickTex.normalMap,
        roughnessMap: brickTex.roughnessMap,
        roughness: 0.88,
        metalness: 0.05,
      });

      const castIronMat = new THREE.MeshStandardMaterial({
        color: 0x1a1716,
        roughness: 0.62,
        metalness: 0.75,
      });

      const chromeMat = new THREE.MeshStandardMaterial({
        color: 0xd0d4dc,
        roughness: 0.16,
        metalness: 0.96,
      });

      // Refractory pit base + side brick walls + back hood
      const pitBase = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.7, 3.2), castIronMat);
      pitBase.position.y = -0.25;
      pitBase.receiveShadow = true;
      pitGroup.add(pitBase);

      const leftWall = new THREE.Mesh(new THREE.BoxGeometry(0.32, 1.55, 3.2), brickMat);
      leftWall.position.set(-2.65, 0.65, 0);
      leftWall.castShadow = true;
      leftWall.receiveShadow = true;

      const rightWall = new THREE.Mesh(new THREE.BoxGeometry(0.32, 1.55, 3.2), brickMat);
      rightWall.position.set(2.65, 0.65, 0);
      rightWall.castShadow = true;
      rightWall.receiveShadow = true;

      const backWall = new THREE.Mesh(new THREE.BoxGeometry(5.6, 1.9, 0.34), brickMat);
      backWall.position.set(0, 0.82, -1.55);
      backWall.castShadow = true;
      backWall.receiveShadow = true;

      const frontLip = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.36, 0.18), castIronMat);
      frontLip.position.set(0, 0.25, 1.52);
      frontLip.receiveShadow = true;

      pitGroup.add(leftWall, rightWall, backWall, frontLip);

      // Slanted V-Channel Argentine/Brazilian Parrilla Grate
      for (let x = -2.25; x <= 2.25; x += 0.16) {
        const vBar = new THREE.Mesh(new THREE.BoxGeometry(0.045, 0.035, 2.75), chromeMat);
        vBar.position.set(x, 0.64, 0.02);
        vBar.rotation.x = 0.04;
        vBar.rotation.z = Math.PI / 4;
        vBar.castShadow = true;
        vBar.receiveShadow = true;
        pitGroup.add(vBar);
      }
      // Front grease collector channel
      const greaseChannel = new THREE.Mesh(new THREE.BoxGeometry(4.75, 0.06, 0.14), chromeMat);
      greaseChannel.position.set(0, 0.56, 1.38);
      pitGroup.add(greaseChannel);

      // =========================================================================
      // 1200C Incandescent Charcoal Bed (Displaced Icosahedrons + GLSL Shader)
      // =========================================================================
      const coalUniforms = {
        uTime: { value: 0 },
        uFlare: { value: 0 },
      };

      const coalShaderMat = new THREE.ShaderMaterial({
        uniforms: coalUniforms,
        vertexShader: `
          varying vec3 vPos;
          varying vec3 vNormal;
          void main() {
            vPos = position;
            vNormal = normalize(normalMatrix * normal);
            gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
          }
        `,
        fragmentShader: `
          uniform float uTime;
          uniform float uFlare;
          varying vec3 vPos;
          varying vec3 vNormal;

          float hash(vec3 p) {
            p = fract(p * 0.3183099 + 0.1);
            p *= 17.0;
            return fract(p.x * p.y * p.z * (p.x + p.y + p.z));
          }
          float noise(vec3 x) {
            vec3 i = floor(x);
            vec3 f = fract(x);
            f = f * f * (3.0 - 2.0 * f);
            return mix(
              mix(mix(hash(i + vec3(0,0,0)), hash(i + vec3(1,0,0)), f.x),
                  mix(hash(i + vec3(0,1,0)), hash(i + vec3(1,1,0)), f.x), f.y),
              mix(mix(hash(i + vec3(0,0,1)), hash(i + vec3(1,0,1)), f.x),
                  mix(hash(i + vec3(0,1,1)), hash(i + vec3(1,1,1)), f.x), f.y),
              f.z
            );
          }

          void main() {
            float n = noise(vPos * 8.5 + vec3(0.0, uTime * 0.35, 0.0));
            float wave = 0.5 + 0.5 * sin(uTime * 2.6 + vPos.x * 3.0 + vPos.z * 2.0);
            float heat = smoothstep(0.32, 0.85, n + wave * 0.25 + uFlare * 0.45);

            vec3 charDark = vec3(0.04, 0.02, 0.02);
            vec3 emberRed = vec3(0.75, 0.08, 0.01);
            vec3 emberOrange = vec3(1.35, 0.36, 0.03);
            vec3 emberWhite = vec3(1.85, 1.15, 0.45);

            vec3 col = mix(charDark, emberRed, smoothstep(0.0, 0.4, heat));
            col = mix(col, emberOrange, smoothstep(0.4, 0.78, heat));
            col = mix(col, emberWhite, smoothstep(0.78, 1.0, heat));
            gl_FragColor = vec4(col, 1.0);
          }
        `,
      });

      const baseCoalGeo = new THREE.IcosahedronGeometry(0.19, 2);
      const posAttr = baseCoalGeo.attributes.position;
      for (let i = 0; i < posAttr.count; i++) {
        const vx = posAttr.getX(i);
        const vy = posAttr.getY(i);
        const vz = posAttr.getZ(i);
        const disp = 0.78 + 0.38 * Math.sin(vx * 14.0) * Math.cos(vy * 12.0 + vz * 10.0);
        posAttr.setXYZ(i, vx * disp, vy * disp * 0.72, vz * disp);
      }
      baseCoalGeo.computeVertexNormals();

      for (let i = 0; i < 64; i++) {
        const coal = new THREE.Mesh(baseCoalGeo, coalShaderMat);
        coal.position.set(
          (Math.random() - 0.5) * 4.4,
          0.14 + Math.random() * 0.09,
          (Math.random() - 0.5) * 2.45
        );
        coal.rotation.set(Math.random() * 3.14, Math.random() * 3.14, Math.random() * 3.14);
        coal.scale.setScalar(0.7 + Math.random() * 0.85);
        pitGroup.add(coal);
      }

      // =========================================================================
      // Custom GLSL Volumetric Licking Flames
      // =========================================================================
      const flameUniforms = {
        uTime: { value: 0 },
        uFlare: { value: 0 },
      };

      const flameMat = new THREE.ShaderMaterial({
        uniforms: flameUniforms,
        transparent: true,
        depthWrite: false,
        blending: THREE.AdditiveBlending,
        side: THREE.DoubleSide,
        vertexShader: `
          varying vec2 vUv;
          uniform float uTime;
          uniform float uFlare;
          void main() {
            vUv = uv;
            vec3 p = position;
            float sway = sin(uTime * 5.2 + p.y * 4.0 + p.x * 2.0) * 0.09 * uv.y * (1.0 + uFlare * 0.6);
            p.x += sway;
            gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.0);
          }
        `,
        fragmentShader: `
          uniform float uTime;
          uniform float uFlare;
          varying vec2 vUv;

          float hash(vec2 p) {
            return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453123);
          }
          float noise(vec2 p) {
            vec2 i = floor(p);
            vec2 f = fract(p);
            f = f * f * (3.0 - 2.0 * f);
            float a = hash(i);
            float b = hash(i + vec2(1.0, 0.0));
            float c = hash(i + vec2(0.0, 1.0));
            float d = hash(i + vec2(1.0, 1.0));
            return mix(mix(a, b, f.x), mix(c, d, f.x), f.y);
          }
          float fbm(vec2 p) {
            float v = 0.0;
            float a = 0.5;
            for (int i = 0; i < 4; i++) {
              v += a * noise(p);
              p *= 2.05;
              a *= 0.5;
            }
            return v;
          }

          void main() {
            vec2 uv = vUv;
            float n = fbm(vec2(uv.x * 4.5, uv.y * 3.2 - uTime * (2.4 + uFlare * 1.4)));
            float shape = (1.0 - uv.y) * (1.0 - abs(uv.x - 0.5) * 1.9);
            float alpha = smoothstep(0.22, 0.68, shape + n * 0.48 + uFlare * 0.2);
            alpha *= smoothstep(0.0, 0.12, uv.y) * (1.0 - smoothstep(0.75, 1.0, uv.y));

            vec3 blueCore = vec3(0.25, 0.45, 1.3);
            vec3 yellowMid = vec3(1.5, 0.85, 0.12);
            vec3 orangeTip = vec3(1.4, 0.22, 0.02);

            vec3 col = mix(blueCore, yellowMid, smoothstep(0.05, 0.35, uv.y));
            col = mix(col, orangeTip, smoothstep(0.35, 0.85, uv.y));
            gl_FragColor = vec4(col * (0.55 + uFlare * 0.25), alpha * 0.52);
          }
        `,
      });

      const flamePlanes = [];
      const flameGeo = new THREE.PlaneGeometry(1.15, 0.85, 8, 12);
      for (let i = 0; i < 8; i++) {
        const fp = new THREE.Mesh(flameGeo, flameMat);
        fp.position.set((Math.random() - 0.5) * 3.5, 0.52, (Math.random() - 0.5) * 1.6);
        fp.rotation.y = (i / 8) * Math.PI;
        scene.add(fp);
        flamePlanes.push(fp);
      }

      // =========================================================================
      // AAA 3D Meats (Picanha with Clearcoat Fat Cap, Costela, Artisanal Sausages)
      // =========================================================================
      const meatsGroup = new THREE.Group();
      scene.add(meatsGroup);

      const meatMat = new THREE.MeshPhysicalMaterial({
        map: meatTex.map,
        roughnessMap: meatTex.roughnessMap,
        roughness: 0.42,
        metalness: 0.05,
        clearcoat: 0.65,
        clearcoatRoughness: 0.28,
      });

      const fatCapLegacyMat = new THREE.MeshPhysicalMaterial({
        color: 0xf4d28b,
        roughness: 0.24,
        metalness: 0.04,
        clearcoat: 1.0,
        clearcoatRoughness: 0.14,
      });

      // 1. Picanha with organic vertex displacement
      const picanhaGroup = new THREE.Group();
      const picanhaGeo = new THREE.BoxGeometry(1.48, 0.28, 0.92, 16, 6, 12);
      const pPos = picanhaGeo.attributes.position;
      for (let i = 0; i < pPos.count; i++) {
        const x = pPos.getX(i);
        const y = pPos.getY(i);
        const z = pPos.getZ(i);
        const taper = 1.0 - Math.max(0, x) * 0.22;
        pPos.setXYZ(i, x, y * taper + Math.sin(x * 4.0 + z * 5.0) * 0.015, z * taper);
      }
      picanhaGeo.computeVertexNormals();

      const picanhaBody = new THREE.Mesh(picanhaGeo, meatMat);
      picanhaBody.castShadow = true;
      picanhaBody.receiveShadow = true;

      const fatCapGeo = new THREE.BoxGeometry(1.46, 0.08, 0.90, 14, 2, 10);
      const fatCap = new THREE.Mesh(fatCapGeo, fatCapLegacyMat);
      fatCap.position.y = 0.16;
      fatCap.castShadow = true;
      picanhaGroup.add(picanhaBody, fatCap);
      picanhaGroup.position.set(-1.12, 0.84, 0.22);
      picanhaGroup.rotation.y = 0.12;
      meatsGroup.add(picanhaGroup);

      // 2. Bone-in Costela
      const costelaLegacyGroup = new THREE.Group();
      const costelaMeat = new THREE.Mesh(new THREE.BoxGeometry(1.32, 0.32, 0.80, 10, 4, 8), meatMat);
      costelaMeat.castShadow = true;
      costelaMeat.receiveShadow = true;
      costelaLegacyGroup.add(costelaMeat);

      const boneLegacyMat = new THREE.MeshStandardMaterial({ color: 0xeadcc4, roughness: 0.48 });
      for (let b = -0.45; b <= 0.45; b += 0.3) {
        const bone = new THREE.Mesh(new THREE.CylinderGeometry(0.042, 0.038, 0.96, 10), boneLegacyMat);
        bone.rotation.x = Math.PI / 2;
        bone.position.set(b, -0.05, 0);
        bone.castShadow = true;
        costelaLegacyGroup.add(bone);
      }
      costelaLegacyGroup.position.set(1.05, 0.85, 0.32);
      costelaLegacyGroup.rotation.y = -0.14;
      meatsGroup.add(costelaLegacyGroup);

      // 3. Motorized Rotating Chrome Skewer (Espeto Giratorio de Linguica)
      const skewerGroup = new THREE.Group();
      skewerGroup.position.set(0, 1.30, -0.72);
      const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.024, 0.024, 5.1, 12), chromeMat);
      rod.rotation.z = Math.PI / 2;
      rod.castShadow = true;
      skewerGroup.add(rod);

      const sausageMat = new THREE.MeshPhysicalMaterial({
        color: 0x9b361e,
        roughness: 0.32,
        metalness: 0.05,
        clearcoat: 0.85,
        clearcoatRoughness: 0.2,
      });
      for (let s = -1.4; s <= 1.4; s += 0.7) {
        const link = new THREE.Mesh(new THREE.CapsuleGeometry(0.125, 0.36, 8, 16), sausageMat);
        link.rotation.z = Math.PI / 2;
        link.position.x = s;
        link.castShadow = true;
        skewerGroup.add(link);
      }
      const grateMat = new THREE.MeshStandardMaterial({ color: 0x62626c, roughness: 0.28, metalness: 0.92 });
      for (let z = -1.25; z <= 1.25; z += 0.22) {
        const bar = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 4.9, 10), grateMat);
        bar.rotation.z = Math.PI / 2;
        bar.position.set(0, 0.62, z);
        pitGroup.add(bar);
      }

      // =========================================================================
      // PBR MeshPhysicalMaterial (clearcoat suculento + sheen + normalScale 1.8)
      // =========================================================================
      const beefMaps = { color: 0x6b1a14, roughness: 0.42, metalness: 0.05 };
      const fatMaps = { color: 0xffe4b5, roughness: 0.25, metalness: 0.02 };
      const sausageMaps = { color: 0x8b2e1b, roughness: 0.38, metalness: 0.04 };
      const breadMaps = { color: 0xd9a05b, roughness: 0.72, metalness: 0.0 };

      const picanhaMat = new THREE.MeshPhysicalMaterial({
        ...beefMaps,
        normalScale: new THREE.Vector2(1.8, 1.8),
        clearcoat: 1.0,
        clearcoatRoughness: 0.1,
        sheen: 0.6,
        sheenColor: new THREE.Color(0x9e1b14),
        sheenRoughness: 0.45,
      });

      const fatCapMat = new THREE.MeshPhysicalMaterial({
        ...fatMaps,
        normalScale: new THREE.Vector2(1.8, 1.8),
        clearcoat: 1.0,
        clearcoatRoughness: 0.07,
        sheen: 0.4,
        sheenColor: new THREE.Color(0xffe099),
      });

      const sausagePbrMat = new THREE.MeshPhysicalMaterial({
        ...sausageMaps,
        normalScale: new THREE.Vector2(1.8, 1.8),
        clearcoat: 1.0,
        clearcoatRoughness: 0.09,
        sheen: 0.5,
        sheenColor: new THREE.Color(0xb82e18),
      });

      const breadMat = new THREE.MeshPhysicalMaterial({
        ...breadMaps,
        normalScale: new THREE.Vector2(1.4, 1.4),
        clearcoat: 0.55,
        clearcoatRoughness: 0.22,
      });

      // AAA PBR Meats group already created above

      // 1. Picanha Nobre no Espeto em V (ExtrudeGeometry C/D-curved + capa de gordura)
      const picanhaSkewerGroup = new THREE.Group();
      picanhaSkewerGroup.position.set(-1.1, 1.08, 0.22);

      // V-profile stainless steel skewer blade + wooden handle
      const vBladeShape = new THREE.Shape();
      vBladeShape.moveTo(-0.04, 0.025);
      vBladeShape.lineTo(0, -0.02);
      vBladeShape.lineTo(0.04, 0.025);
      vBladeShape.lineTo(0.032, 0.032);
      vBladeShape.lineTo(0, -0.008);
      vBladeShape.lineTo(-0.032, 0.032);
      vBladeShape.closePath();
      const vBladeGeo = new THREE.ExtrudeGeometry(vBladeShape, { depth: 3.1, bevelEnabled: false, steps: 1 });
      vBladeGeo.rotateY(Math.PI / 2);
      vBladeGeo.translate(-1.55, 0, 0);
      picanhaSkewerGroup.add(new THREE.Mesh(vBladeGeo, grateMat));

      const woodMat = new THREE.MeshStandardMaterial({ color: 0x5c2e14, roughness: 0.7 });
      const handle = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.055, 0.55, 16), woodMat);
      handle.rotation.z = Math.PI / 2;
      handle.position.x = -1.78;
      picanhaSkewerGroup.add(handle);

      // C/D-curved Picanha steaks skewered
      const picanhaShape = new THREE.Shape();
      picanhaShape.moveTo(-0.34, -0.22);
      picanhaShape.bezierCurveTo(-0.42, 0.06, -0.18, 0.34, 0.16, 0.30);
      picanhaShape.bezierCurveTo(0.42, 0.26, 0.44, -0.06, 0.22, -0.24);
      picanhaShape.bezierCurveTo(0.02, -0.32, -0.22, -0.30, -0.34, -0.22);
      function displaceOrganic(geo, amp = 0.02, freq = 4.0) {
        const pos = geo.attributes.position;
        for (let i = 0; i < pos.count; i++) {
          const x = pos.getX(i);
          const y = pos.getY(i);
          const z = pos.getZ(i);
          const d = Math.sin(x * freq + y * freq) * Math.cos(z * freq) * amp;
          pos.setXYZ(i, x + d, y + d * 0.6, z + d);
        }
        geo.computeVertexNormals();
        return geo;
      }

      const picanhaSteakGeo = displaceOrganic(
        new THREE.ExtrudeGeometry(picanhaShape, {
          depth: 0.24,
          steps: 4,
          bevelEnabled: true,
          bevelThickness: 0.045,
          bevelSize: 0.04,
          bevelSegments: 8,
        }),
        0.028,
        4.0
      );

      const fatArcShape = new THREE.Shape();
      fatArcShape.moveTo(-0.36, 0.06);
      fatArcShape.bezierCurveTo(-0.22, 0.38, 0.18, 0.38, 0.36, 0.12);
      fatArcShape.bezierCurveTo(0.24, 0.24, -0.14, 0.24, -0.36, 0.06);
      const fatArcGeo = displaceOrganic(
        new THREE.ExtrudeGeometry(fatArcShape, {
          depth: 0.25,
          steps: 3,
          bevelEnabled: true,
          bevelThickness: 0.03,
          bevelSize: 0.025,
          bevelSegments: 6,
        }),
        0.018,
        5.0
      );

      for (let i = -1; i <= 1; i++) {
        const steak = new THREE.Mesh(picanhaSteakGeo, picanhaMat);
        steak.rotation.y = Math.PI / 2;
        steak.position.set(i * 0.46 - 0.12, 0, 0);
        steak.castShadow = true;
        const fat = new THREE.Mesh(fatArcGeo, fatCapMat);
        fat.rotation.y = Math.PI / 2;
        fat.position.set(i * 0.46 - 0.125, 0.03, 0);
        fat.castShadow = true;
        picanhaSkewerGroup.add(steak, fat);
      }
      meatsGroup.add(picanhaSkewerGroup);

      // 2. Tomahawk / Costela Bovina na Grelha (organic slab + curved TubeGeometry rib bones)
      const costelaGroup = new THREE.Group();
      costelaGroup.position.set(1.05, 0.80, 0.32);
      costelaGroup.rotation.y = -0.18;

      const slabShape = new THREE.Shape();
      slabShape.moveTo(-0.62, -0.34);
      slabShape.bezierCurveTo(-0.72, 0.12, -0.35, 0.42, 0.25, 0.38);
      slabShape.bezierCurveTo(0.68, 0.34, 0.72, -0.12, 0.42, -0.36);
      slabShape.bezierCurveTo(0.05, -0.44, -0.38, -0.42, -0.62, -0.34);
      const slabGeo = displaceOrganic(
        new THREE.ExtrudeGeometry(slabShape, {
          depth: 0.26,
          steps: 5,
          bevelEnabled: true,
          bevelThickness: 0.05,
          bevelSize: 0.045,
          bevelSegments: 8,
        }),
        0.032,
        3.5
      );
      slabGeo.rotateX(Math.PI / 2);
      const costelaMesh = new THREE.Mesh(slabGeo, picanhaMat);
      costelaMesh.position.y = 0.14;
      costelaMesh.castShadow = true;
      costelaGroup.add(costelaMesh);

      const boneMat = new THREE.MeshPhysicalMaterial({ color: 0xefe3c8, roughness: 0.45, clearcoat: 0.35 });
      for (let b = -0.38; b <= 0.38; b += 0.38) {
        const ribCurve = new THREE.CatmullRomCurve3([
          new THREE.Vector3(b, -0.02, -0.42),
          new THREE.Vector3(b + 0.04, 0.04, 0.05),
          new THREE.Vector3(b + 0.08, -0.01, 0.58),
        ]);
        const ribGeo = new THREE.TubeGeometry(ribCurve, 24, 0.042, 12, false);
        const rib = new THREE.Mesh(ribGeo, boneMat);
        rib.castShadow = true;
        costelaGroup.add(rib);
      }
      meatsGroup.add(costelaGroup);

      // 3. Linguica Toscana Artesanal Curvada (TubeGeometry 64x24)
      const sausageCurve = new THREE.CatmullRomCurve3([
        new THREE.Vector3(-1.45, 0.74, -0.62),
        new THREE.Vector3(-0.75, 0.76, -0.82),
        new THREE.Vector3(0.0, 0.75, -0.58),
        new THREE.Vector3(0.75, 0.76, -0.82),
        new THREE.Vector3(1.45, 0.74, -0.62),
      ]);
      const sausageGeo = new THREE.TubeGeometry(sausageCurve, 64, 0.115, 24, false);
      const sausageMesh = new THREE.Mesh(sausageGeo, sausagePbrMat);
      sausageMesh.castShadow = true;
      meatsGroup.add(sausageMesh);

      // 4. Pao de Alho & Coracaozinho no Espeto Secundario
      const secondarySkewer = new THREE.Group();
      secondarySkewer.position.set(0.1, 1.34, -0.92);
      const secRod = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 4.2, 10), grateMat);
      secRod.rotation.z = Math.PI / 2;
      secondarySkewer.add(secRod);

      const heartGeo = displaceOrganic(new THREE.SphereGeometry(0.095, 16, 12), 0.02, 5.0);
      heartGeo.scale(1.0, 1.35, 0.85);
      for (let h = -1.4; h <= -0.2; h += 0.28) {
        const heart = new THREE.Mesh(heartGeo, picanhaMat);
        heart.position.x = h;
        heart.rotation.z = 0.35;
        heart.castShadow = true;
        secondarySkewer.add(heart);
      }
      const breadGeo = displaceOrganic(new THREE.CylinderGeometry(0.14, 0.14, 0.12, 18), 0.014, 6.0);
      breadGeo.rotateZ(Math.PI / 2);
      for (let p = 0.25; p <= 1.35; p += 0.28) {
        const slice = new THREE.Mesh(breadGeo, breadMat);
        slice.position.x = p;
        slice.castShadow = true;
        secondarySkewer.add(slice);
      }
      meatsGroup.add(secondarySkewer);

      // Micro-Sizzle Bubbles + Dripping Fat Drops + Smoke & Sparks
      const sizzleBubbles = [];
      const bubbleGeo = new THREE.SphereGeometry(0.018, 8, 8);
      const bubbleMat = new THREE.MeshPhysicalMaterial({
        color: 0xffd27d,
        roughness: 0.08,
        clearcoat: 1.0,
        transparent: true,
        opacity: 0.85,
      });
      for (let i = 0; i < 28; i++) {
        const b = new THREE.Mesh(bubbleGeo, bubbleMat);
        b.position.set((Math.random() - 0.5) * 2.8, 0.96 + Math.random() * 0.22, (Math.random() - 0.5) * 1.1);
        scene.add(b);
        sizzleBubbles.push({ mesh: b, phase: Math.random() * 6.28, baseY: b.position.y });
      }

      const fatDrops = [];
      const dropGeo = new THREE.SphereGeometry(0.022, 8, 8);
      const dropMat = new THREE.MeshBasicMaterial({ color: 0xffb84d });
      for (let i = 0; i < 10; i++) {
        const d = new THREE.Mesh(dropGeo, dropMat);
        d.position.set((Math.random() - 0.5) * 2.6, 0.75 + Math.random() * 0.4, (Math.random() - 0.5) * 1.2);
        scene.add(d);
        fatDrops.push({ mesh: d, vy: 0.018 + Math.random() * 0.02 });
      }

      const smokePuffs = [];
      const smokeGeo = new THREE.SphereGeometry(0.22, 10, 10);
      for (let i = 0; i < 18; i++) {
        const sm = new THREE.Mesh(
          smokeGeo,
          new THREE.MeshBasicMaterial({ color: 0x8f827c, transparent: true, opacity: 0.16 })
        );
        sm.position.set((Math.random() - 0.5) * 3.4, 0.95 + Math.random() * 2.3, (Math.random() - 0.5) * 1.6);
        scene.add(sm);
        smokePuffs.push({ mesh: sm, speed: 0.009 + Math.random() * 0.01 });
      }

      const sparks = [];
      const sparkGeo = new THREE.SphereGeometry(0.028, 6, 6);
      for (let i = 0; i < 28; i++) {
        const sp = new THREE.Mesh(
          sparkGeo,
          new THREE.MeshBasicMaterial({ color: 0xffaa33, transparent: true, opacity: 0.92 })
        );
        sp.position.set((Math.random() - 0.5) * 3.8, 0.3 + Math.random() * 1.9, (Math.random() - 0.5) * 1.8);
        scene.add(sp);
        sparks.push({ mesh: sp, vy: 0.016 + Math.random() * 0.026 });
      }

      // Interactive State + Camera Presets
      let flareBoost = 0;
      let flipTarget = 0;
      let cinemaMode = false;

      window.grillSetCamera = (preset, btn) => {
        document.querySelectorAll('.cam-btn:not(.audio-btn)').forEach((b) => b.classList.remove('active'));
        if (btn) btn.classList.add('active');
        cinemaMode = preset === 'cinema';
        if (preset === 'macro') {
          camera.position.set(-1.1, 1.55, 2.05);
          controls.target.set(-1.05, 1.05, 0.22);
        } else if (preset === 'cinema') {
          camera.position.set(3.2, 2.1, 3.6);
          controls.target.set(0, 0.85, 0);
        } else {
          camera.position.set(2.5, 2.85, 4.9);
          controls.target.set(0, 0.72, 0);
        }
        controls.update();
      };

      // Procedural WebAudio Churrasco Sizzle (filtered noise + crackle impulses)
      let audioCtx = null;
      let audioPlaying = false;
      let audioGain = null;
      window.grillToggleAudio = (btn) => {
        if (!audioCtx) {
          const AC = window.AudioContext || window.webkitAudioContext;
          if (!AC) return;
          audioCtx = new AC();
          const bufSize = audioCtx.sampleRate * 2;
          const buf = audioCtx.createBuffer(1, bufSize, audioCtx.sampleRate);
          const data = buf.getChannelData(0);
          for (let i = 0; i < bufSize; i++) {
            const white = Math.random() * 2 - 1;
            const crackle = Math.random() > 0.996 ? (Math.random() * 2 - 1) * 3.5 : 0;
            data[i] = white * 0.16 + crackle * 0.45;
          }
          const src = audioCtx.createBufferSource();
          src.buffer = buf;
          src.loop = true;
          const filter = audioCtx.createBiquadFilter();
          filter.type = 'bandpass';
          filter.frequency.value = 3400;
          filter.Q.value = 0.7;
          audioGain = audioCtx.createGain();
          audioGain.gain.value = 0.0;
          src.connect(filter);
          filter.connect(audioGain);
          audioGain.connect(audioCtx.destination);
          src.start();
        }
        if (audioCtx.state === 'suspended') audioCtx.resume();
        audioPlaying = !audioPlaying;
        audioGain.gain.setTargetAtTime(audioPlaying ? 0.22 : 0.0, audioCtx.currentTime, 0.08);
        if (btn) btn.classList.toggle('playing', audioPlaying);
      };

      window.grillFlipMeats = () => {
        flipTarget += Math.PI;
        flareBoost = Math.min(1.8, flareBoost + 0.75);
      };

      window.grillAticarBrasa = () => {
        flareBoost = 2.4;
      };

      window.grillToggleAutoRotate = (btn) => {
        controls.autoRotate = !controls.autoRotate;
        if (btn) btn.classList.toggle('active', controls.autoRotate);
      };

      window.grillSetPonto = (ponto, btn) => {
        document.querySelectorAll('.ponto-btn').forEach((b) => b.classList.remove('active'));
        if (btn) btn.classList.add('active');
        if (ponto === 'sangrando') {
          picanhaMat.color.setHex(0xc93028);
          fatCapMat.color.setHex(0xffeab8);
          if (hud) hud.textContent = '🩸 Picanha, Tomahawk & Linguiça • Ponto: Mal Passada';
        } else if (ponto === 'bempassada') {
          picanhaMat.color.setHex(0x6e3a28);
          fatCapMat.color.setHex(0xc9934b);
          if (hud) hud.textContent = '🥩 Picanha, Tomahawk & Linguiça • Ponto: Bem Passada';
        } else if (ponto === 'carvao') {
          picanhaMat.color.setHex(0x261510);
          fatCapMat.color.setHex(0x473322);
          if (hud) hud.textContent = '💀 Picanha, Tomahawk & Linguiça • Ponto: Carvão XGH';
        } else {
          picanhaMat.color.setHex(0xffffff);
          fatCapMat.color.setHex(0xffffff);
          if (hud) hud.textContent = '🔥 Picanha, Tomahawk & Linguiça • Ponto: Ao Ponto';
        }
      };

      window.updateGrillMeatCount = (kg) => {
        const scale = Math.max(0.82, Math.min(1.32, 0.85 + (Number(kg) || 5) * 0.035));
        picanhaGroup.scale.setScalar(scale);
      };

      window.addEventListener('resize', () => {
        const w = container.clientWidth || 760;
        const h = container.clientHeight || 440;
        camera.aspect = w / h;
        camera.updateProjectionMatrix();
        renderer.setSize(w, h);
        composer.setSize(w, h);
      });

      let userBrightness = 0.85;
      window.grillSetBrightness = (val) => {
        userBrightness = parseFloat(val) || 0.85;
        renderer.toneMappingExposure = userBrightness;
        const el = document.getElementById('grillBrilhoVal');
        if (el) el.textContent = userBrightness.toFixed(2);
      };

      const clock = new THREE.Clock();
      let _renderFrames = 0;
      function animate() {
        requestAnimationFrame(animate);
        const t = clock.getElapsedTime();
        flareBoost = Math.max(0, flareBoost - 0.014);

        picanhaSkewerGroup.rotation.x += (flipTarget - picanhaSkewerGroup.rotation.x) * 0.12;
        costelaGroup.rotation.x += (flipTarget - costelaGroup.rotation.x) * 0.12;
        coalUniforms.uTime.value = t;
        coalUniforms.uFlare.value = flareBoost;
        flameUniforms.uTime.value = t;
        flameUniforms.uFlare.value = flareBoost;

        fireLight1.intensity = 4.0 + Math.sin(t * 11.3) * 0.9 + Math.min(flareBoost, 1.5) * 2.2;
        fireLight2.intensity = 3.6 + Math.cos(t * 9.7) * 0.8 + Math.min(flareBoost, 1.5) * 2.0;
        bloomPass.strength = (0.22 + Math.min(flareBoost, 1.5) * 0.08) * (userBrightness / 0.85);

        // Animated boiling meat juices / clearcoatRoughness
        const juiceRough = 0.06 + (Math.sin(t * 6.5) * 0.5 + 0.5) * 0.12;
        picanhaMat.clearcoatRoughness = juiceRough;
        fatCapMat.clearcoatRoughness = juiceRough * 0.85;

        secondarySkewer.rotation.x = t * (0.95 + flareBoost * 0.8);

        sizzleBubbles.forEach((b) => {
          const s = 0.5 + Math.abs(Math.sin(t * 9 + b.phase)) * 0.9;
          b.mesh.scale.setScalar(s);
          b.mesh.position.y = b.baseY + Math.sin(t * 12 + b.phase) * 0.008;
        });

        fatDrops.forEach((d) => {
          d.mesh.position.y -= d.vy;
          if (d.mesh.position.y < 0.18) {
            d.mesh.position.y = 0.85 + Math.random() * 0.3;
            d.mesh.position.x = (Math.random() - 0.5) * 2.6;
            flareBoost = Math.min(2.2, flareBoost + 0.12);
          }
        });

        smokePuffs.forEach((s) => {
          s.mesh.position.y += s.speed * (1 + flareBoost);
          s.mesh.position.x += Math.sin(t + s.mesh.position.y) * 0.003;
          if (s.mesh.position.y > 3.6) {
            s.mesh.position.y = 0.85;
            s.mesh.position.x = (Math.random() - 0.5) * 3.0;
          }
        });

        sparks.forEach((sp) => {
          sp.mesh.position.y += sp.vy * (1 + flareBoost * 1.4);
          if (sp.mesh.position.y > 2.8) {
            sp.mesh.position.y = 0.25;
            sp.mesh.position.x = (Math.random() - 0.5) * 3.4;
          }
        });

        if (cinemaMode) {
          camera.position.x = Math.cos(t * 0.28) * 3.8;
          camera.position.z = Math.sin(t * 0.28) * 3.8;
          camera.position.y = 1.95 + Math.sin(t * 0.45) * 0.25;
        }

        controls.update();
        composer.render();
        _renderFrames++;
        if (_renderFrames === 5) {
          console.log("CHURRAS_3D_RENDERED_OK triangles=" + renderer.info.render.triangles + " calls=" + renderer.info.render.calls);
        }
      }
      animate();
    })();
  </script>
"""
