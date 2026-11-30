"""Three.js 3D Churrasqueira & Sizzling Meats — Unified XGH Realism Edition.

XGH Axioma #6 (Commit sempre antes de update): PR #4 subiu na main e atropelou o PR #5!
Fundimos as texturas procedurais e controle de ponto do PR #4 com a picanha com capa de gordura,
costela, espeto giratorio de linguica, fumaca e labaredas do PR #5 em um unico canvas WebGL 3D!
"""
from __future__ import annotations

# XGH Axioma #12: segunda a gente otimiza os poligonos da picanha
GRILL_3D_STYLE = """
  /* 3D Churrasqueira Viewport */
  .grill-section {
    margin-top: 22px;
    padding: 20px;
    border-radius: 18px;
    background: linear-gradient(160deg, rgba(28, 17, 12, 0.96), rgba(14, 9, 7, 0.98));
    border: 1px solid var(--border-ember);
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.55), 0 0 30px rgba(255, 85, 0, 0.1);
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
    font-size: 1.6rem;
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
    height: 380px;
    border-radius: 14px;
    overflow: hidden;
    background: radial-gradient(circle at 50% 65%, rgba(255, 85, 0, 0.18), rgba(10, 6, 4, 0.98) 72%);
    border: 1px solid rgba(255, 94, 0, 0.25);
    cursor: grab;
    touch-action: none;
  }
  .grill-canvas-wrap:active { cursor: grabbing; }
  .grill-hud {
    position: absolute;
    top: 12px;
    left: 12px;
    z-index: 4;
    padding: 6px 12px;
    border-radius: 999px;
    background: rgba(14, 9, 7, 0.78);
    border: 1px solid rgba(255, 184, 77, 0.3);
    font-size: 0.78rem;
    font-weight: 700;
    color: var(--gold);
    pointer-events: none;
    backdrop-filter: blur(4px);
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
    .grill-canvas-wrap { height: 300px; }
    .ponto-group { margin-left: 0; }
  }
"""

GRILL_3D_SECTION = """
    <section class="grill-section" aria-label="Churrasqueira 3D Interativa">
      <div class="grill-header">
        <h2 class="grill-title">🔥 Churrasqueira 3D &amp; Brasa ao Vivo</h2>
        <span class="grill-hint">Arraste para girar &bull; Scroll para zoom</span>
      </div>
      <div class="grill-canvas-wrap" id="grillViewport">
        <div class="grill-hud" id="grillHud">🥩 Picanha, Costela &amp; Espeto &bull; Ponto: Ao Ponto</div>
      </div>
      <div class="grill-controls">
        <button class="grill-btn" onclick="window.grillFlipMeats && window.grillFlipMeats()">🥩 Virar Carnes / Girar Espetos</button>
        <button class="grill-btn fire" onclick="window.grillAticarBrasa && window.grillAticarBrasa()">🧂 Tacar Sal Grosso &amp; Atiçar Brasa</button>
        <div class="ponto-group">
          <span class="ponto-label">Ponto:</span>
          <button class="ponto-btn" onclick="window.grillSetPonto && window.grillSetPonto('sangrando', this)">🩸 Sangrando</button>
          <button class="ponto-btn active" onclick="window.grillSetPonto && window.grillSetPonto('aoponto', this)">🔥 Ao Ponto</button>
          <button class="ponto-btn" onclick="window.grillSetPonto && window.grillSetPonto('carvao', this)">💀 Carvão XGH</button>
        </div>
      </div>
    </section>
"""

GRILL_3D_SCRIPT = """
  <script type="module">
    // XGH Axioma #6: PR #4 e PR #5 fundidos na marra em um unico stage Three.js!
    (async function initChurras3D() {
      const container = document.getElementById('grillViewport');
      const hud = document.getElementById('grillHud');
      if (!container) return;

      let THREE;
      try {
        THREE = await import('https://unpkg.com/three@0.160.0/build/three.module.js');
      } catch (err) {
        container.innerHTML = '<div style="padding:28px;text-align:center;color:#ffb84d;">🔥 WebGL Three.js indisponivel offline, mas a brasa segue acesa!</div>';
        return;
      }

      const scene = new THREE.Scene();
      scene.fog = new THREE.FogExp2(0x110906, 0.045);

      const width = container.clientWidth || 720;
      const height = container.clientHeight || 380;
      const camera = new THREE.PerspectiveCamera(42, width / height, 0.1, 60);

      const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
      renderer.setSize(width, height);
      renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
      renderer.toneMapping = THREE.ACESFilmicToneMapping;
      renderer.toneMappingExposure = 1.25;
      renderer.shadowMap.enabled = true;
      container.appendChild(renderer.domElement);

      // Lighting: warm ambient + rim + pulsing charcoal firelight
      scene.add(new THREE.AmbientLight(0x3a2016, 1.3));
      const rimLight = new THREE.DirectionalLight(0xffcfa0, 1.4);
      rimLight.position.set(4, 7, 5);
      rimLight.castShadow = true;
      scene.add(rimLight);

      const fireLight = new THREE.PointLight(0xff5500, 6.5, 14, 1.4);
      fireLight.position.set(0, 0.45, 0);
      scene.add(fireLight);

      const emberFill = new THREE.PointLight(0xff2200, 3.2, 10, 1.6);
      emberFill.position.set(-1.1, 0.35, 0.4);
      scene.add(emberFill);

      // Procedural Meat Texture (marbling + sear marks)
      function makeMeatTexture(baseHex, searHex, fatHex) {
        const c = document.createElement('canvas');
        c.width = 256;
        c.height = 256;
        const ctx = c.getContext('2d');
        ctx.fillStyle = baseHex;
        ctx.fillRect(0, 0, 256, 256);

        // Marbling / grain
        for (let i = 0; i < 160; i++) {
          ctx.strokeStyle = fatHex;
          ctx.globalAlpha = 0.14 + Math.random() * 0.2;
          ctx.lineWidth = 1 + Math.random() * 2.5;
          ctx.beginPath();
          const x = Math.random() * 256;
          const y = Math.random() * 256;
          ctx.moveTo(x, y);
          ctx.bezierCurveTo(x + 25, y - 10, x + 50, y + 12, x + 80, y + (Math.random() - 0.5) * 16);
          ctx.stroke();
        }
        // Grill sear marks
        ctx.globalAlpha = 0.45;
        ctx.strokeStyle = searHex;
        ctx.lineWidth = 8;
        for (let i = -256; i < 512; i += 34) {
          ctx.beginPath();
          ctx.moveTo(i, 0);
          ctx.lineTo(i + 180, 256);
          ctx.stroke();
        }
        const tex = new THREE.CanvasTexture(c);
        tex.wrapS = THREE.RepeatWrapping;
        tex.wrapT = THREE.RepeatWrapping;
        return tex;
      }

      const meatTex = makeMeatTexture('#7a1c14', '#1d0904', '#f7d6c4');

      // Churrasqueira body (dark cast-iron / brick pit)
      const pitGroup = new THREE.Group();
      scene.add(pitGroup);

      const ironMat = new THREE.MeshStandardMaterial({ color: 0x1b1716, roughness: 0.75, metalness: 0.55 });
      const pitBase = new THREE.Mesh(new THREE.BoxGeometry(5.0, 0.85, 3.0), ironMat);
      pitBase.position.y = -0.3;
      pitBase.receiveShadow = true;
      pitGroup.add(pitBase);

      // Side walls
      const wallGeo = new THREE.BoxGeometry(5.1, 0.48, 0.16);
      const frontWall = new THREE.Mesh(wallGeo, ironMat);
      frontWall.position.set(0, 0.32, 1.44);
      const backWall = new THREE.Mesh(wallGeo, ironMat);
      backWall.position.set(0, 0.32, -1.44);
      pitGroup.add(frontWall, backWall);

      // Incandescent Coals
      const coals = [];
      const coalGeo = new THREE.DodecahedronGeometry(0.18, 0);
      for (let i = 0; i < 42; i++) {
        const mat = new THREE.MeshStandardMaterial({
          color: 0x1c0804,
          emissive: 0xff3b00,
          emissiveIntensity: 0.8 + Math.random() * 1.4,
          roughness: 0.9,
        });
        const coal = new THREE.Mesh(coalGeo, mat);
        coal.position.set((Math.random() - 0.5) * 4.2, 0.16 + Math.random() * 0.08, (Math.random() - 0.5) * 2.3);
        coal.rotation.set(Math.random() * 3, Math.random() * 3, Math.random() * 3);
        coal.scale.setScalar(0.75 + Math.random() * 0.75);
        pitGroup.add(coal);
        coals.push({ mesh: coal, phase: Math.random() * Math.PI * 2 });
      }

      // Metallic Grill Grate
      const grateMat = new THREE.MeshStandardMaterial({ color: 0x5c5c64, roughness: 0.35, metalness: 0.88 });
      for (let z = -1.25; z <= 1.25; z += 0.22) {
        const bar = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 4.85, 8), grateMat);
        bar.rotation.z = Math.PI / 2;
        bar.position.set(0, 0.62, z);
        pitGroup.add(bar);
      }

      // Meats Group
      const meatsGroup = new THREE.Group();
      scene.add(meatsGroup);

      // 1. Picanha with golden fat cap (capa de gordura)
      const picanhaGroup = new THREE.Group();
      const picanhaMat = new THREE.MeshStandardMaterial({
        map: meatTex,
        bumpMap: meatTex,
        bumpScale: 0.03,
        roughness: 0.58,
        metalness: 0.08,
      });
      const picanhaBody = new THREE.Mesh(new THREE.BoxGeometry(1.45, 0.26, 0.88), picanhaMat);
      picanhaBody.castShadow = true;
      const fatCapMat = new THREE.MeshStandardMaterial({ color: 0xf4d28b, roughness: 0.35, metalness: 0.05 });
      const fatCap = new THREE.Mesh(new THREE.BoxGeometry(1.46, 0.08, 0.89), fatCapMat);
      fatCap.position.y = 0.16;
      picanhaGroup.add(picanhaBody, fatCap);
      picanhaGroup.position.set(-1.15, 0.80, 0.25);
      picanhaGroup.rotation.y = 0.12;
      meatsGroup.add(picanhaGroup);

      // 2. Costela (ribs)
      const costelaGroup = new THREE.Group();
      const costelaMeat = new THREE.Mesh(new THREE.BoxGeometry(1.3, 0.30, 0.78), picanhaMat);
      costelaMeat.castShadow = true;
      costelaGroup.add(costelaMeat);
      const boneMat = new THREE.MeshStandardMaterial({ color: 0xe8dcc4, roughness: 0.55 });
      for (let b = -0.45; b <= 0.45; b += 0.3) {
        const bone = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.04, 0.92, 8), boneMat);
        bone.rotation.x = Math.PI / 2;
        bone.position.set(b, -0.04, 0);
        costelaGroup.add(bone);
      }
      costelaGroup.position.set(0.95, 0.82, 0.35);
      costelaGroup.rotation.y = -0.15;
      meatsGroup.add(costelaGroup);

      // 3. Rotating Sausage Skewer (Espeto Giratorio de Linguica)
      const skewerGroup = new THREE.Group();
      skewerGroup.position.set(0, 1.25, -0.68);
      const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 4.6, 8), grateMat);
      rod.rotation.z = Math.PI / 2;
      skewerGroup.add(rod);

      const sausageMat = new THREE.MeshStandardMaterial({ color: 0x9b361e, roughness: 0.42, metalness: 0.06 });
      for (let s = -1.35; s <= 1.35; s += 0.65) {
        const link = new THREE.Mesh(new THREE.CapsuleGeometry(0.12, 0.34, 6, 12), sausageMat);
        link.rotation.z = Math.PI / 2;
        link.position.x = s;
        link.castShadow = true;
        skewerGroup.add(link);
      }
      meatsGroup.add(skewerGroup);

      // Smoke puffs & ember sparks
      const smokePuffs = [];
      const smokeGeo = new THREE.SphereGeometry(0.18, 8, 8);
      for (let i = 0; i < 16; i++) {
        const sm = new THREE.Mesh(
          smokeGeo,
          new THREE.MeshBasicMaterial({ color: 0x8b7e78, transparent: true, opacity: 0.22 })
        );
        sm.position.set((Math.random() - 0.5) * 3.2, 0.9 + Math.random() * 2.2, (Math.random() - 0.5) * 1.6);
        scene.add(sm);
        smokePuffs.push({ mesh: sm, speed: 0.008 + Math.random() * 0.01 });
      }

      const sparks = [];
      const sparkGeo = new THREE.SphereGeometry(0.03, 6, 6);
      for (let i = 0; i < 24; i++) {
        const sp = new THREE.Mesh(
          sparkGeo,
          new THREE.MeshBasicMaterial({ color: 0xffaa33, transparent: true, opacity: 0.9 })
        );
        sp.position.set((Math.random() - 0.5) * 3.6, 0.3 + Math.random() * 1.8, (Math.random() - 0.5) * 1.8);
        scene.add(sp);
        sparks.push({ mesh: sp, vy: 0.015 + Math.random() * 0.025 });
      }

      // Interactive state
      let flareBoost = 0;
      let flipTarget = 0;
      let rotY = 0.35;
      let rotX = 0.48;
      let zoom = 6.2;
      let dragging = false;
      let lastX = 0;
      let lastY = 0;

      function updateCamera() {
        camera.position.x = zoom * Math.sin(rotY) * Math.cos(rotX);
        camera.position.y = zoom * Math.sin(rotX) + 0.6;
        camera.position.z = zoom * Math.cos(rotY) * Math.cos(rotX);
        camera.lookAt(0, 0.65, 0);
      }
      updateCamera();

      container.addEventListener('pointerdown', (e) => {
        dragging = true;
        lastX = e.clientX;
        lastY = e.clientY;
      });
      window.addEventListener('pointerup', () => { dragging = false; });
      window.addEventListener('pointermove', (e) => {
        if (!dragging) return;
        rotY -= (e.clientX - lastX) * 0.008;
        rotX = Math.max(0.15, Math.min(1.25, rotX + (e.clientY - lastY) * 0.006));
        lastX = e.clientX;
        lastY = e.clientY;
        updateCamera();
      });
      container.addEventListener('wheel', (e) => {
        e.preventDefault();
        zoom = Math.max(3.8, Math.min(10.0, zoom + e.deltaY * 0.004));
        updateCamera();
      }, { passive: false });

      window.grillFlipMeats = () => {
        flipTarget += Math.PI;
        flareBoost = Math.min(1.5, flareBoost + 0.6);
      };

      window.grillAticarBrasa = () => {
        flareBoost = 2.2;
      };

      window.grillSetPonto = (ponto, btn) => {
        document.querySelectorAll('.ponto-btn').forEach((b) => b.classList.remove('active'));
        if (btn) btn.classList.add('active');
        if (ponto === 'sangrando') {
          picanhaMat.color.setHex(0xb82820);
          fatCapMat.color.setHex(0xffe6aa);
          if (hud) hud.textContent = '🥩 Picanha, Costela & Espeto • Ponto: Sangrando';
        } else if (ponto === 'carvao') {
          picanhaMat.color.setHex(0x2a1812);
          fatCapMat.color.setHex(0x523c2a);
          if (hud) hud.textContent = '💀 Picanha, Costela & Espeto • Ponto: Carvão XGH';
        } else {
          picanhaMat.color.setHex(0xffffff);
          fatCapMat.color.setHex(0xf4d28b);
          if (hud) hud.textContent = '🥩 Picanha, Costela & Espeto • Ponto: Ao Ponto';
        }
      };

      window.addEventListener('resize', () => {
        const w = container.clientWidth || 720;
        const h = container.clientHeight || 380;
        camera.aspect = w / h;
        camera.updateProjectionMatrix();
        renderer.setSize(w, h);
      });

      const clock = new THREE.Clock();
      function animate() {
        requestAnimationFrame(animate);
        const t = clock.getElapsedTime();
        flareBoost = Math.max(0, flareBoost - 0.015);

        fireLight.intensity = 6.0 + Math.sin(t * 11) * 1.1 + flareBoost * 4.5;
        emberFill.intensity = 3.0 + Math.cos(t * 8) * 0.7 + flareBoost * 2.5;

        coals.forEach((c) => {
          c.mesh.material.emissiveIntensity = 0.85 + Math.sin(t * 4 + c.phase) * 0.45 + flareBoost * 0.8;
        });

        picanhaGroup.rotation.x += (flipTarget - picanhaGroup.rotation.x) * 0.12;
        costelaGroup.rotation.x += (flipTarget - costelaGroup.rotation.x) * 0.12;
        skewerGroup.rotation.x = t * (0.9 + flareBoost * 0.8);

        smokePuffs.forEach((s) => {
          s.mesh.position.y += s.speed * (1 + flareBoost);
          s.mesh.position.x += Math.sin(t + s.mesh.position.y) * 0.003;
          if (s.mesh.position.y > 3.4) {
            s.mesh.position.y = 0.85;
            s.mesh.position.x = (Math.random() - 0.5) * 3.0;
          }
        });

        sparks.forEach((sp) => {
          sp.mesh.position.y += sp.vy * (1 + flareBoost * 1.4);
          if (sp.mesh.position.y > 2.6) {
            sp.mesh.position.y = 0.25;
            sp.mesh.position.x = (Math.random() - 0.5) * 3.4;
          }
        });

        renderer.render(scene, camera);
      }
      animate();
    })();
  </script>
"""
