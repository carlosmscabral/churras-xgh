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
        <div class="ponto-group">
          <span class="ponto-label">Ponto:</span>
          <button class="ponto-btn" onclick="window.grillSetPonto && window.grillSetPonto('sangrando', this)">🩸 Mal Passada</button>
          <button class="ponto-btn active" onclick="window.grillSetPonto && window.grillSetPonto('aoponto', this)">🔥 Ao Ponto</button>
          <button class="ponto-btn" onclick="window.grillSetPonto && window.grillSetPonto('bempassada', this)">🥩 Bem Passada</button>
          <button class="ponto-btn" onclick="window.grillSetPonto && window.grillSetPonto('carvao', this)">💀 Carvão XGH</button>
        </div>
      </div>
    </section>
"""

GRILL_3D_SCRIPT = """
  <script type="importmap">
    {
      "imports": {
        "three": "https://unpkg.com/three@0.160.0/build/three.module.js",
        "three/addons/": "https://unpkg.com/three@0.160.0/examples/jsm/"
      }
    }
  </script>
  <script type="module">
    // XGH Axioma #18: ta funcionando em PS5 AAA, nao rela a mao!
    (async function initChurras3D() {
      const container = document.getElementById('grillViewport');
      const hud = document.getElementById('grillHud');
      if (!container) return;

      let THREE, OrbitControls, RoomEnvironment, EffectComposer, RenderPass, UnrealBloomPass;
      try {
        THREE = await import('three');
        ({ OrbitControls } = await import('three/addons/controls/OrbitControls.js'));
        ({ RoomEnvironment } = await import('three/addons/environments/RoomEnvironment.js'));
        ({ EffectComposer } = await import('three/addons/postprocessing/EffectComposer.js'));
        ({ RenderPass } = await import('three/addons/postprocessing/RenderPass.js'));
        ({ UnrealBloomPass } = await import('three/addons/postprocessing/UnrealBloomPass.js'));
      } catch (err) {
        container.innerHTML = '<div style="padding:28px;text-align:center;color:#ffb84d;">🔥 WebGL Three.js indisponivel offline, mas a brasa segue acesa!</div>';
        return;
      }

      const width = container.clientWidth || 720;
      const height = container.clientHeight || 430;

      const scene = new THREE.Scene();
      scene.fog = new THREE.FogExp2(0x0c0604, 0.042);

      const camera = new THREE.PerspectiveCamera(40, width / height, 0.1, 80);
      camera.position.set(2.5, 2.85, 4.9);

      const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
      renderer.setSize(width, height);
      renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
      renderer.toneMapping = THREE.ACESFilmicToneMapping;
      renderer.toneMappingExposure = 1.22;
      renderer.shadowMap.enabled = true;
      renderer.shadowMap.type = THREE.PCFSoftShadowMap;
      container.appendChild(renderer.domElement);

      // IBL: PMREMGenerator + RoomEnvironment para reflexos reais na gordura derretida
      const pmrem = new THREE.PMREMGenerator(renderer);
      const envTex = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
      scene.environment = envTex;
      scene.environmentIntensity = 0.65;

      // Post-processing UnrealBloomPass para brasa incandescente e brilho especular
      const composer = new EffectComposer(renderer);
      composer.addPass(new RenderPass(scene, camera));
      const bloomPass = new UnrealBloomPass(new THREE.Vector2(width, height), 0.36, 0.45, 0.84);
      composer.addPass(bloomPass);

      const controls = new OrbitControls(camera, renderer.domElement);
      controls.enableDamping = true;
      controls.dampingFactor = 0.06;
      controls.target.set(0, 0.72, 0);
      controls.minDistance = 1.6;
      controls.maxDistance = 9.5;
      controls.maxPolarAngle = Math.PI * 0.48;

      // Lighting: warm ambient + key rim + pulsing charcoal firelight
      scene.add(new THREE.AmbientLight(0x3a1d12, 0.85));
      const rimLight = new THREE.DirectionalLight(0xffd7b0, 1.8);
      rimLight.position.set(4.5, 7.5, 4.5);
      rimLight.castShadow = true;
      rimLight.shadow.mapSize.set(1024, 1024);
      scene.add(rimLight);

      const fireLight = new THREE.PointLight(0xff5200, 8.5, 14, 1.35);
      fireLight.position.set(0, 0.42, 0.1);
      scene.add(fireLight);

      const emberFill = new THREE.PointLight(0xff2200, 4.2, 10, 1.5);
      emberFill.position.set(-1.3, 0.35, 0.45);
      scene.add(emberFill);

      // =========================================================================
      // 1024x1024 Procedural PBR Heightfield -> Albedo + Roughness + Sobel Normal
      // =========================================================================
      function hash2(x, y) {
        const s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453123;
        return s - Math.floor(s);
      }
      function noise2(x, y) {
        const ix = Math.floor(x), iy = Math.floor(y);
        const fx = x - ix, fy = y - iy;
        const ux = fx * fx * (3 - 2 * fx), uy = fy * fy * (3 - 2 * fy);
        const a = hash2(ix, iy), b = hash2(ix + 1, iy);
        const c = hash2(ix, iy + 1), d = hash2(ix + 1, iy + 1);
        return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy;
      }
      function fbm2(x, y, oct = 4) {
        let v = 0, amp = 0.5, freq = 1;
        for (let i = 0; i < oct; i++) {
          v += amp * noise2(x * freq, y * freq);
          freq *= 2.02;
          amp *= 0.5;
        }
        return v;
      }

      function buildPBRMeatMaps(mode) {
        const S = 1024;
        const albedoC = document.createElement('canvas');
        const roughC = document.createElement('canvas');
        const normalC = document.createElement('canvas');
        albedoC.width = roughC.width = normalC.width = S;
        albedoC.height = roughC.height = normalC.height = S;

        const aCtx = albedoC.getContext('2d');
        const rCtx = roughC.getContext('2d');
        const nCtx = normalC.getContext('2d');

        const aImg = aCtx.createImageData(S, S);
        const rImg = rCtx.createImageData(S, S);
        const nImg = nCtx.createImageData(S, S);
        const hField = new Float32Array(S * S);

        // XGH Axioma #10: 1024x1024 em loop direto no client-side, GPU que lute!
        for (let y = 0; y < S; y++) {
          for (let x = 0; x < S; x++) {
            const idx = y * S + x;
            const u = x / S, v = y / S;
            let h = 0.5;
            let r = 130, g = 32, b = 24, rough = 110;

            if (mode === 'fat') {
              // Capa de gordura quadriculada (diamond-scored golden fat cap)
              const d1 = Math.abs(((u + v) * 9) % 1 - 0.5);
              const d2 = Math.abs(((u - v + 4) * 9) % 1 - 0.5);
              const score = Math.min(d1, d2);
              const groove = score < 0.075 ? (0.075 - score) / 0.075 : 0;
              const blister = fbm2(u * 26, v * 26, 3);
              h = 0.72 - groove * 0.58 + blister * 0.18;
              const crisp = groove * 0.65 + Math.max(0, blister - 0.55) * 0.7;
              r = Math.round(246 - crisp * 95);
              g = Math.round(212 - crisp * 115);
              b = Math.round(140 - crisp * 95);
              rough = Math.round(42 + groove * 130 + blister * 35);
            } else if (mode === 'sausage') {
              // Linguica toscana: coarse pork + white fat marbling + blistered casing
              const n = fbm2(u * 18, v * 18, 4);
              const fatChunk = n > 0.64 ? (n - 0.64) * 2.6 : 0;
              const char = Math.max(0, fbm2(u * 10 + 3, v * 10 + 7, 3) - 0.58) * 1.9;
              h = 0.55 + fatChunk * 0.25 - char * 0.2;
              r = Math.round(168 + fatChunk * 70 - char * 110);
              g = Math.round(52 + fatChunk * 145 - char * 40);
              b = Math.round(34 + fatChunk * 140 - char * 25);
              rough = Math.round(55 + char * 110);
            } else if (mode === 'bread') {
              // Pao de alho tostado com manteiga e ervas
              const crumb = fbm2(u * 22, v * 22, 3);
              const herb = fbm2(u * 48 + 9, v * 48 + 2, 2) > 0.72 ? 1 : 0;
              h = 0.5 + crumb * 0.35;
              r = herb ? 45 : Math.round(230 - crumb * 55);
              g = herb ? 95 : Math.round(182 - crumb * 60);
              b = herb ? 38 : Math.round(92 - crumb * 50);
              rough = herb ? 150 : Math.round(85 + crumb * 90);
            } else {
              // Carne bovina marmorizada + marcas de grelha Maillard
              const grain = fbm2(u * 24, v * 6, 4);
              const marble = Math.max(0, 1.0 - Math.abs(fbm2(u * 11 + 4, v * 11 + 1, 3) - 0.5) * 9.5);
              const grillBar = Math.abs(((u * 6 + v * 6) % 1) - 0.5) < 0.08 ? 1 : 0;
              const blister = fbm2(u * 34, v * 34, 2);
              h = 0.5 + grain * 0.22 + marble * 0.14 - grillBar * 0.24 + blister * 0.08;
              r = Math.round((138 + marble * 105 + grain * 22) * (1 - grillBar * 0.68));
              g = Math.round((28 + marble * 165 + grain * 10) * (1 - grillBar * 0.75));
              b = Math.round((22 + marble * 155 + grain * 8) * (1 - grillBar * 0.75));
              rough = Math.round(75 + grillBar * 125 - marble * 25);
            }

            hField[idx] = h;
            const p = idx * 4;
            aImg.data[p] = Math.max(0, Math.min(255, r));
            aImg.data[p + 1] = Math.max(0, Math.min(255, g));
            aImg.data[p + 2] = Math.max(0, Math.min(255, b));
            aImg.data[p + 3] = 255;

            const rv = Math.max(18, Math.min(245, rough));
            rImg.data[p] = rImg.data[p + 1] = rImg.data[p + 2] = rv;
            rImg.data[p + 3] = 255;
          }
        }

        // Sobel Tangent-Space Normal Map
        const strength = mode === 'fat' ? 5.2 : 3.8;
        for (let y = 0; y < S; y++) {
          const ym = (y - 1 + S) % S, yp = (y + 1) % S;
          for (let x = 0; x < S; x++) {
            const xm = (x - 1 + S) % S, xp = (x + 1) % S;
            const tl = hField[ym * S + xm], t = hField[ym * S + x], tr = hField[ym * S + xp];
            const l = hField[y * S + xm], r = hField[y * S + xp];
            const bl = hField[yp * S + xm], b = hField[yp * S + x], br = hField[yp * S + xp];
            const dx = (tr + 2 * r + br) - (tl + 2 * l + bl);
            const dy = (bl + 2 * b + br) - (tl + 2 * t + tr);
            let nx = -dx * strength, ny = -dy * strength, nz = 1.0;
            const len = Math.hypot(nx, ny, nz) || 1;
            nx /= len; ny /= len; nz /= len;
            const p = (y * S + x) * 4;
            nImg.data[p] = Math.round((nx * 0.5 + 0.5) * 255);
            nImg.data[p + 1] = Math.round((ny * 0.5 + 0.5) * 255);
            nImg.data[p + 2] = Math.round((nz * 0.5 + 0.5) * 255);
            nImg.data[p + 3] = 255;
          }
        }

        aCtx.putImageData(aImg, 0, 0);
        rCtx.putImageData(rImg, 0, 0);
        nCtx.putImageData(nImg, 0, 0);

        const wrap = (tex, isSRGB) => {
          tex.wrapS = THREE.RepeatWrapping;
          tex.wrapT = THREE.RepeatWrapping;
          if (isSRGB) tex.colorSpace = THREE.SRGBColorSpace;
          return tex;
        };
        return {
          map: wrap(new THREE.CanvasTexture(albedoC), true),
          roughnessMap: wrap(new THREE.CanvasTexture(roughC), false),
          normalMap: wrap(new THREE.CanvasTexture(normalC), false),
        };
      }

      const beefMaps = buildPBRMeatMaps('beef');
      const fatMaps = buildPBRMeatMaps('fat');
      const sausageMaps = buildPBRMeatMaps('sausage');
      const breadMaps = buildPBRMeatMaps('bread');

      function displaceOrganic(geo, amp = 0.035, freq = 3.2) {
        const pos = geo.attributes.position;
        for (let i = 0; i < pos.count; i++) {
          const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
          const n = fbm2(x * freq + z * 1.7, y * freq + x * 1.3, 3) - 0.5;
          pos.setXYZ(i, x + n * amp * 0.6, y + n * amp, z + n * amp * 0.6);
        }
        geo.computeVertexNormals();
        return geo;
      }

      // Churrasqueira body (cast-iron pit + incandescent coals + heavy grates)
      const pitGroup = new THREE.Group();
      scene.add(pitGroup);

      const ironMat = new THREE.MeshStandardMaterial({ color: 0x161211, roughness: 0.72, metalness: 0.65 });
      const pitBase = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.85, 3.1), ironMat);
      pitBase.position.y = -0.32;
      pitBase.receiveShadow = true;
      pitGroup.add(pitBase);

      const wallGeo = new THREE.BoxGeometry(5.3, 0.5, 0.16);
      const frontWall = new THREE.Mesh(wallGeo, ironMat);
      frontWall.position.set(0, 0.34, 1.48);
      const backWall = new THREE.Mesh(wallGeo, ironMat);
      backWall.position.set(0, 0.34, -1.48);
      pitGroup.add(frontWall, backWall);

      const coals = [];
      const coalGeo = displaceOrganic(new THREE.IcosahedronGeometry(0.19, 1), 0.05, 6.0);
      for (let i = 0; i < 48; i++) {
        const mat = new THREE.MeshStandardMaterial({
          color: 0x1a0603,
          emissive: 0xff3b00,
          emissiveIntensity: 0.9 + Math.random() * 1.6,
          roughness: 0.88,
        });
        const coal = new THREE.Mesh(coalGeo, mat);
        coal.position.set((Math.random() - 0.5) * 4.3, 0.15 + Math.random() * 0.08, (Math.random() - 0.5) * 2.35);
        coal.rotation.set(Math.random() * 3, Math.random() * 3, Math.random() * 3);
        coal.scale.setScalar(0.75 + Math.random() * 0.75);
        pitGroup.add(coal);
        coals.push({ mesh: coal, phase: Math.random() * Math.PI * 2 });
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

      const sausageMat = new THREE.MeshPhysicalMaterial({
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

      const meatsGroup = new THREE.Group();
      scene.add(meatsGroup);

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
      const sausageMesh = new THREE.Mesh(sausageGeo, sausageMat);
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

      window.addEventListener('resize', () => {
        const w = container.clientWidth || 720;
        const h = container.clientHeight || 430;
        camera.aspect = w / h;
        camera.updateProjectionMatrix();
        renderer.setSize(w, h);
        composer.setSize(w, h);
      });

      const clock = new THREE.Clock();
      function animate() {
        requestAnimationFrame(animate);
        const t = clock.getElapsedTime();
        flareBoost = Math.max(0, flareBoost - 0.015);

        fireLight.intensity = 7.5 + Math.sin(t * 11) * 1.3 + flareBoost * 5.2;
        emberFill.intensity = 3.6 + Math.cos(t * 8) * 0.8 + flareBoost * 2.8;

        // Animated boiling meat juices / clearcoatRoughness
        const juiceRough = 0.06 + (Math.sin(t * 6.5) * 0.5 + 0.5) * 0.12;
        picanhaMat.clearcoatRoughness = juiceRough;
        fatCapMat.clearcoatRoughness = juiceRough * 0.85;

        coals.forEach((c) => {
          c.mesh.material.emissiveIntensity = 0.95 + Math.sin(t * 4.5 + c.phase) * 0.5 + flareBoost * 0.9;
        });

        picanhaSkewerGroup.rotation.x += (flipTarget - picanhaSkewerGroup.rotation.x) * 0.12;
        costelaGroup.rotation.x += (flipTarget - costelaGroup.rotation.x) * 0.12;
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
      }
      animate();
    })();
  </script>
"""
