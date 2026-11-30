"""Three.js 3D Churrasqueira & Sizzling Meats — XGH Realism Edition."""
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
    background: radial-gradient(circle at 50% 60%, #2a1208 0%, #0a0605 80%);
    border: 1px solid rgba(255, 140, 0, 0.25);
    cursor: grab;
    touch-action: none;
  }
  .grill-canvas-wrap:active { cursor: grabbing; }
  .grill-hud {
    position: absolute;
    top: 10px;
    left: 12px;
    padding: 5px 10px;
    border-radius: 8px;
    background: rgba(13, 9, 7, 0.72);
    border: 1px solid rgba(255, 140, 0, 0.35);
    font-size: 0.74rem;
    font-weight: 700;
    color: var(--gold);
    pointer-events: none;
  }
  .grill-controls {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-top: 14px;
    align-items: center;
  }
  .grill-btn {
    padding: 10px 14px;
    border-radius: 10px;
    border: 1px solid var(--border-ember);
    background: var(--bg-card);
    color: var(--text-main);
    font-weight: 700;
    font-size: 0.85rem;
    cursor: pointer;
    transition: transform 0.12s, border-color 0.15s, background 0.15s;
  }
  .grill-btn:hover { border-color: var(--gold); color: var(--gold); transform: translateY(-1px); }
  .grill-btn.fire {
    background: linear-gradient(135deg, #c92a2a, #ff5500);
    border-color: #ff8c00;
    color: #fff;
  }
  .ponto-group {
    display: flex;
    align-items: center;
    gap: 6px;
    margin-left: auto;
    flex-wrap: wrap;
  }
  .ponto-label {
    font-size: 0.78rem;
    font-weight: 700;
    color: var(--text-muted);
    text-transform: uppercase;
  }
  .ponto-btn {
    padding: 7px 11px;
    border-radius: 8px;
    border: 1px solid var(--border-ember);
    background: var(--bg-charcoal);
    color: var(--text-muted);
    font-size: 0.78rem;
    font-weight: 700;
    cursor: pointer;
  }
  .ponto-btn.active {
    background: rgba(255, 85, 0, 0.25);
    border-color: var(--ember);
    color: #fff;
  }
"""

GRILL_3D_SECTION = """
    <section class="grill-section">
      <div class="grill-header">
        <h2 class="grill-title">🔥 Churrasqueira 3D Interativa (Three.js)</h2>
        <span class="grill-hint">Arraste para girar a câmera &bull; Scroll para zoom</span>
      </div>
      <div class="grill-canvas-wrap" id="grillViewport">
        <div class="grill-hud" id="grillHud">🥩 Picanha, Linguiça &amp; Espetos &bull; Ponto: Ao Ponto</div>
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
  <script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
  <script>
    // XGH Axioma #22: se queimar a picanha 3D a culpa e do dev-1
    (function initChurras3D() {
      const container = document.getElementById('grillViewport');
      if (!container) return;

      if (typeof THREE === 'undefined') {
        container.innerHTML = '<div style="padding:36px;text-align:center;color:#ffb703;">WebGL/Three.js offline — mas a brasa continua acesa no servidor! 🔥</div>';
        return;
      }

      let renderer;
      try {
        renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
      } catch (e) {
        container.innerHTML = '<div style="padding:36px;text-align:center;color:#ffb703;">Seu navegador nao suporta WebGL, mas o churrasco ta garantido! 🥩</div>';
        return;
      }

      renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
      renderer.setSize(container.clientWidth, container.clientHeight);
      renderer.shadowMap.enabled = true;
      renderer.shadowMap.type = THREE.PCFSoftShadowMap;
      renderer.toneMapping = THREE.ACESFilmicToneMapping;
      renderer.toneMappingExposure = 1.25;
      container.appendChild(renderer.domElement);

      const scene = new THREE.Scene();
      scene.fog = new THREE.FogExp2(0x120805, 0.045);

      const camera = new THREE.PerspectiveCamera(42, container.clientWidth / container.clientHeight, 0.1, 100);
      let camTheta = 0.45, camPhi = 0.72, camRadius = 9.2;

      function updateCamera() {
        camera.position.x = camRadius * Math.sin(camPhi) * Math.sin(camTheta);
        camera.position.y = camRadius * Math.cos(camPhi) + 1.0;
        camera.position.z = camRadius * Math.sin(camPhi) * Math.cos(camTheta);
        camera.lookAt(0, 0.5, 0);
      }
      updateCamera();

      // Drag & zoom controls
      let isDragging = false, prevX = 0, prevY = 0;
      container.addEventListener('pointerdown', (e) => {
        isDragging = true; prevX = e.clientX; prevY = e.clientY;
      });
      window.addEventListener('pointerup', () => { isDragging = false; });
      window.addEventListener('pointermove', (e) => {
        if (!isDragging) return;
        const dx = e.clientX - prevX, dy = e.clientY - prevY;
        prevX = e.clientX; prevY = e.clientY;
        camTheta -= dx * 0.008;
        camPhi = Math.max(0.28, Math.min(1.32, camPhi - dy * 0.007));
        updateCamera();
      });
      container.addEventListener('wheel', (e) => {
        e.preventDefault();
        camRadius = Math.max(5.2, Math.min(14.5, camRadius + e.deltaY * 0.005));
        updateCamera();
      }, { passive: false });

      // Lighting
      scene.add(new THREE.AmbientLight(0x3a1c12, 0.75));
      const rimLight = new THREE.DirectionalLight(0xffb703, 0.85);
      rimLight.position.set(5, 8, -4);
      rimLight.castShadow = true;
      scene.add(rimLight);

      const emberLight1 = new THREE.PointLight(0xff4500, 3.4, 12);
      emberLight1.position.set(-1.4, 0.25, 0.4);
      scene.add(emberLight1);

      const emberLight2 = new THREE.PointLight(0xff7b00, 3.0, 12);
      emberLight2.position.set(1.4, 0.25, -0.4);
      scene.add(emberLight2);

      // Procedural CanvasTexture for marbled meat + grill sear marks
      function makeMeatTexture(baseHex, fatHex, searAlpha) {
        const c = document.createElement('canvas');
        c.width = 256; c.height = 256;
        const ctx = c.getContext('2d');
        ctx.fillStyle = baseHex;
        ctx.fillRect(0, 0, 256, 256);

        // Marbling fibers
        ctx.strokeStyle = fatHex;
        ctx.lineWidth = 2;
        for (let i = 0; i < 48; i++) {
          ctx.globalAlpha = 0.18 + Math.random() * 0.22;
          ctx.beginPath();
          const y = Math.random() * 256;
          ctx.moveTo(0, y);
          ctx.bezierCurveTo(85, y + (Math.random() - 0.5) * 30, 170, y + (Math.random() - 0.5) * 30, 256, y + (Math.random() - 0.5) * 20);
          ctx.stroke();
        }
        // Grill sear marks
        ctx.globalAlpha = searAlpha;
        ctx.strokeStyle = '#160904';
        ctx.lineWidth = 10;
        for (let x = -40; x < 300; x += 36) {
          ctx.beginPath();
          ctx.moveTo(x, 0);
          ctx.lineTo(x + 60, 256);
          ctx.stroke();
        }
        const tex = new THREE.CanvasTexture(c);
        tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
        return tex;
      }

      const meatTextures = {
        sangrando: makeMeatTexture('#9e1b24', '#ffd6d6', 0.28),
        aoponto: makeMeatTexture('#7a2418', '#f5cba7', 0.55),
        carvao: makeMeatTexture('#1e120d', '#3b261d', 0.88)
      };

      // Churrasqueira body
      const grillGroup = new THREE.Group();
      scene.add(grillGroup);

      const metalMat = new THREE.MeshStandardMaterial({ color: 0x222020, roughness: 0.55, metalness: 0.75 });
      const chromeMat = new THREE.MeshStandardMaterial({ color: 0xd9d9d9, roughness: 0.22, metalness: 0.92 });

      const tub = new THREE.Mesh(new THREE.BoxGeometry(6.4, 0.9, 3.6), metalMat);
      tub.position.y = -0.25;
      tub.receiveShadow = true;
      grillGroup.add(tub);

      // Chrome grate bars
      for (let z = -1.5; z <= 1.5; z += 0.25) {
        const bar = new THREE.Mesh(new THREE.CylinderGeometry(0.03, 0.03, 6.2, 8), chromeMat);
        bar.rotation.z = Math.PI / 2;
        bar.position.set(0, 0.42, z);
        grillGroup.add(bar);
      }

      // Glowing coals bed
      const coalsGroup = new THREE.Group();
      grillGroup.add(coalsGroup);
      const coalGeo = new THREE.DodecahedronGeometry(0.24, 0);
      const coalMeshes = [];
      for (let i = 0; i < 44; i++) {
        const cMat = new THREE.MeshStandardMaterial({
          color: 0x1a0b07,
          emissive: new THREE.Color(i % 2 === 0 ? 0xff3b00 : 0xff7700),
          emissiveIntensity: 0.7 + Math.random() * 0.9,
          roughness: 0.85
        });
        const coal = new THREE.Mesh(coalGeo, cMat);
        coal.position.set((Math.random() - 0.5) * 5.6, 0.06 + Math.random() * 0.08, (Math.random() - 0.5) * 2.9);
        coal.rotation.set(Math.random() * 3, Math.random() * 3, Math.random() * 3);
        coal.scale.set(0.8 + Math.random() * 0.7, 0.5 + Math.random() * 0.5, 0.8 + Math.random() * 0.7);
        coalsGroup.add(coal);
        coalMeshes.push(coal);
      }

      // Meats group (scaled dynamically by calculator)
      const meatsGroup = new THREE.Group();
      scene.add(meatsGroup);
      let currentPonto = 'aoponto';
      let flipTarget = 0, flipCurrent = 0;
      let flareBoost = 0;

      const fatMat = new THREE.MeshStandardMaterial({ color: 0xf4c468, roughness: 0.3, metalness: 0.05 });
      const sausageMat = new THREE.MeshStandardMaterial({ color: 0xa63a24, roughness: 0.35, metalness: 0.05 });

      function buildMeats(meatKg) {
        while (meatsGroup.children.length) meatsGroup.remove(meatsGroup.children[0]);
        const steakMat = new THREE.MeshStandardMaterial({
          map: meatTextures[currentPonto],
          bumpMap: meatTextures[currentPonto],
          bumpScale: 0.04,
          roughness: currentPonto === 'carvao' ? 0.9 : 0.38,
          metalness: 0.05
        });

        const count = Math.max(2, Math.min(8, Math.round(meatKg / 2.2)));
        for (let i = 0; i < count; i++) {
          const steakWrap = new THREE.Group();
          const steak = new THREE.Mesh(new THREE.BoxGeometry(1.15, 0.28, 0.85), steakMat);
          steak.castShadow = true;
          steakWrap.add(steak);

          // Golden picanha fat cap
          const cap = new THREE.Mesh(new THREE.BoxGeometry(1.17, 0.11, 0.2), fatMat);
          cap.position.set(0, 0.11, 0.36);
          steakWrap.add(cap);

          const row = Math.floor(i / 4);
          const col = i % 4;
          steakWrap.position.set(-2.0 + col * 1.35, 0.58, -0.65 + row * 1.2);
          steakWrap.rotation.y = (Math.random() - 0.5) * 0.25;
          steakWrap.userData = { isSteak: true, baseY: 0.58 };
          meatsGroup.add(steakWrap);
        }

        // Rotating skewers (espetos) with linguica / chicken
        const skewerCount = Math.max(1, Math.min(3, Math.ceil(count / 3)));
        for (let s = 0; s < skewerCount; s++) {
          const skewer = new THREE.Group();
          const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 4.6, 8), chromeMat);
          rod.rotation.x = Math.PI / 2;
          skewer.add(rod);

          for (let k = -1.3; k <= 1.3; k += 0.65) {
            const link = new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.13, 0.45, 12), sausageMat);
            link.rotation.x = Math.PI / 2;
            link.position.z = k;
            skewer.add(link);
          }
          skewer.position.set(-1.6 + s * 1.6, 1.15, 0);
          skewer.userData = { isSkewer: true };
          meatsGroup.add(skewer);
        }
      }

      buildMeats(6.75);

      // Flame & smoke particles
      const particles = [];
      const pGeo = new THREE.SphereGeometry(0.09, 6, 6);
      for (let i = 0; i < 40; i++) {
        const isSmoke = i >= 24;
        const pMat = new THREE.MeshBasicMaterial({
          color: isSmoke ? 0x55443d : (i % 2 === 0 ? 0xff5500 : 0xffb703),
          transparent: true,
          opacity: isSmoke ? 0.28 : 0.78
        });
        const p = new THREE.Mesh(pGeo, pMat);
        p.userData = {
          isSmoke,
          speed: (isSmoke ? 0.012 : 0.024) + Math.random() * 0.018,
          life: Math.random()
        };
        p.position.set((Math.random() - 0.5) * 5.0, 0.2 + Math.random() * 1.8, (Math.random() - 0.5) * 2.5);
        scene.add(p);
        particles.push(p);
      }

      // Public controls
      window.grillFlipMeats = function () {
        flipTarget += Math.PI;
        flareBoost = 1.6;
        if (typeof showToast === 'function') showToast('Virando a picanha na brasa! 🥩🔥');
      };

      window.grillAticarBrasa = function () {
        flareBoost = 3.2;
        if (typeof showToast === 'function') showToast('Sal grosso na brasa! Labareda XGH! 🧂🔥');
      };

      window.grillSetPonto = function (ponto, btn) {
        currentPonto = ponto;
        document.querySelectorAll('.ponto-btn').forEach(b => b.classList.remove('active'));
        if (btn) btn.classList.add('active');
        const label = ponto === 'sangrando' ? 'Sangrando' : (ponto === 'aoponto' ? 'Ao Ponto' : 'Carvao XGH');
        const hud = document.getElementById('grillHud');
        if (hud) hud.textContent = `🥩 Picanha, Linguiça & Espetos • Ponto: ${label}`;
        buildMeats(window._lastMeatKg || 6.75);
      };

      window.updateGrillMeatCount = function (meatKg) {
        window._lastMeatKg = meatKg;
        buildMeats(meatKg);
      };

      window.addEventListener('resize', () => {
        if (!container.clientWidth) return;
        camera.aspect = container.clientWidth / container.clientHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(container.clientWidth, container.clientHeight);
      });

      const clock = new THREE.Clock();
      function animate() {
        requestAnimationFrame(animate);
        const t = clock.getElapsedTime();

        flareBoost = Math.max(0, flareBoost - 0.025);
        emberLight1.intensity = 3.0 + Math.sin(t * 7.3) * 0.6 + flareBoost * 1.4;
        emberLight2.intensity = 2.8 + Math.cos(t * 6.1) * 0.5 + flareBoost * 1.2;

        flipCurrent += (flipTarget - flipCurrent) * 0.12;
        meatsGroup.children.forEach((m, idx) => {
          if (m.userData.isSteak) {
            m.rotation.x = flipCurrent;
            m.position.y = m.userData.baseY + Math.sin(t * 4 + idx) * 0.012;
          } else if (m.userData.isSkewer) {
            m.rotation.z = t * 1.1 + idx;
          }
        });

        coalMeshes.forEach((c, idx) => {
          c.material.emissiveIntensity = 0.65 + Math.sin(t * 3.5 + idx) * 0.3 + flareBoost * 0.4;
        });

        particles.forEach((p) => {
          p.position.y += p.userData.speed * (1 + flareBoost * 0.5);
          p.position.x += Math.sin(t * 3 + p.position.y) * 0.004;
          const maxH = p.userData.isSmoke ? 3.4 : 1.7 + flareBoost * 0.4;
          if (p.position.y > maxH) {
            p.position.y = 0.15;
            p.position.x = (Math.random() - 0.5) * 5.0;
            p.position.z = (Math.random() - 0.5) * 2.5;
          }
          const scale = p.userData.isSmoke ? (0.8 + p.position.y * 0.45) : Math.max(0.1, 1.1 - p.position.y * 0.5);
          p.scale.setScalar(scale);
        });

        renderer.render(scene, camera);
      }
      animate();
    })();
  </script>
"""
