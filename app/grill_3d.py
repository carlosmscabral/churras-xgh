"""ChurrasXGH Three.js 3D Churrasqueira & Sizzling Meats Stage.

XGH Axioma #1: WebGL 3D na sexta 17h59 sem testar placa de video.
"""
from __future__ import annotations

GRILL_3D_STYLE = """
  .grill-stage-card {
    position: relative;
    margin-top: 20px;
    border-radius: 20px;
    background: radial-gradient(circle at 50% 65%, rgba(255, 85, 0, 0.16), rgba(14, 9, 7, 0.98) 70%);
    border: 1px solid var(--border-ember);
    box-shadow: 0 20px 50px rgba(0, 0, 0, 0.7), 0 0 36px rgba(255, 85, 0, 0.12);
    overflow: hidden;
  }
  .grill-canvas-wrap {
    position: relative;
    width: 100%;
    height: 380px;
    cursor: grab;
  }
  .grill-canvas-wrap:active { cursor: grabbing; }
  #churras3d {
    width: 100%;
    height: 100%;
    display: block;
  }
  .grill-hud {
    position: absolute;
    top: 12px;
    left: 14px;
    right: 14px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    pointer-events: none;
    gap: 10px;
    flex-wrap: wrap;
  }
  .grill-pill {
    pointer-events: auto;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 6px 12px;
    border-radius: 999px;
    background: rgba(13, 9, 7, 0.78);
    border: 1px solid rgba(255, 140, 0, 0.4);
    color: var(--gold);
    font-size: 0.76rem;
    font-weight: 700;
    backdrop-filter: blur(6px);
  }
  .grill-controls {
    display: flex;
    gap: 8px;
    pointer-events: auto;
  }
  .grill-btn {
    padding: 6px 12px;
    border-radius: 999px;
    border: 1px solid rgba(255, 140, 0, 0.45);
    background: rgba(33, 22, 17, 0.85);
    color: var(--text-main);
    font-size: 0.76rem;
    font-weight: 700;
    cursor: pointer;
    transition: transform 0.12s ease, background 0.15s ease;
  }
  .grill-btn:hover {
    background: rgba(255, 85, 0, 0.3);
    transform: translateY(-1px);
  }
  .grill-fallback {
    display: none;
    padding: 48px 20px;
    text-align: center;
    color: var(--text-muted);
    font-size: 0.95rem;
  }
"""

GRILL_3D_HTML = """
    <section class="grill-stage-card" aria-label="Churrasqueira 3D Interativa">
      <div class="grill-canvas-wrap" id="grillCanvasWrap">
        <canvas id="churras3d"></canvas>
        <div class="grill-hud">
          <span class="grill-pill">🔥 Brasa 3D ao Vivo &bull; Arraste para girar</span>
          <div class="grill-controls">
            <button class="grill-btn" type="button" id="btnFlipMeat">🔄 Virar Picanha</button>
            <button class="grill-btn" type="button" id="btnStokeFire">🔥 Atiçar Brasa</button>
          </div>
        </div>
        <div class="grill-fallback" id="grillFallback">
          🔥 WebGL indisponível neste navegador — mas a brasa da calculadora segue firme!
        </div>
      </div>
    </section>
"""

GRILL_3D_SCRIPT = """
<script type="module">
  // XGH Axioma #1: WebGL 3D na sexta 17h59 sem testar placa de video
  // XGH Axioma #18: picanha 3D girando, nao rela a mao
  (async function initChurras3D() {
    const canvas = document.getElementById('churras3d');
    const wrap = document.getElementById('grillCanvasWrap');
    const fallback = document.getElementById('grillFallback');
    if (!canvas || !wrap) return;

    let THREE;
    try {
      THREE = await import('https://unpkg.com/three@0.160.0/build/three.module.js');
    } catch (err) {
      canvas.style.display = 'none';
      if (fallback) fallback.style.display = 'block';
      return;
    }

    let renderer;
    try {
      renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
    } catch (err) {
      canvas.style.display = 'none';
      if (fallback) fallback.style.display = 'block';
      return;
    }

    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(wrap.clientWidth, wrap.clientHeight);
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.18;
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;

    const scene = new THREE.Scene();
    scene.fog = new THREE.FogExp2(0x110906, 0.055);

    const camera = new THREE.PerspectiveCamera(42, wrap.clientWidth / wrap.clientHeight, 0.1, 100);
    camera.position.set(0, 4.2, 7.2);
    camera.lookAt(0, 0.7, 0);

    // Lighting: Ambient + Rim + Flickering Charcoal PointLights
    scene.add(new THREE.AmbientLight(0x3a1d12, 1.1));
    const rimLight = new THREE.DirectionalLight(0xffcfa3, 1.35);
    rimLight.position.set(4, 7, 5);
    rimLight.castShadow = true;
    rimLight.shadow.mapSize.set(1024, 1024);
    scene.add(rimLight);

    const fireLight1 = new THREE.PointLight(0xff5500, 5.5, 11, 1.6);
    fireLight1.position.set(-1.1, 0.55, 0.2);
    fireLight1.castShadow = true;
    scene.add(fireLight1);

    const fireLight2 = new THREE.PointLight(0xff9922, 4.2, 10, 1.6);
    fireLight2.position.set(1.2, 0.6, -0.3);
    scene.add(fireLight2);

    // Procedural Textures
    function makeMeatTexture() {
      const c = document.createElement('canvas');
      c.width = 256; c.height = 256;
      const ctx = c.getContext('2d');
      ctx.fillStyle = '#7c1919';
      ctx.fillRect(0, 0, 256, 256);
      // Marbling
      for (let i = 0; i < 120; i++) {
        ctx.strokeStyle = 'rgba(255, 220, 200, 0.22)';
        ctx.lineWidth = 1 + Math.random() * 2;
        ctx.beginPath();
        const x = Math.random() * 256, y = Math.random() * 256;
        ctx.moveTo(x, y);
        ctx.lineTo(x + (Math.random() - 0.5) * 40, y + (Math.random() - 0.5) * 20);
        ctx.stroke();
      }
      // Seared grill marks
      ctx.strokeStyle = 'rgba(28, 10, 6, 0.72)';
      ctx.lineWidth = 8;
      for (let i = -256; i < 512; i += 34) {
        ctx.beginPath();
        ctx.moveTo(i, 0);
        ctx.lineTo(i + 140, 256);
        ctx.stroke();
      }
      const tex = new THREE.CanvasTexture(c);
      tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
      return tex;
    }

    function makeFatTexture() {
      const c = document.createElement('canvas');
      c.width = 128; c.height = 128;
      const ctx = c.getContext('2d');
      const grad = ctx.createLinearGradient(0, 0, 128, 128);
      grad.addColorStop(0, '#fff3d6');
      grad.addColorStop(0.5, '#f2c166');
      grad.addColorStop(1, '#c97b28');
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, 128, 128);
      ctx.strokeStyle = 'rgba(70, 25, 8, 0.45)';
      ctx.lineWidth = 5;
      for (let i = 0; i < 128; i += 24) {
        ctx.beginPath(); ctx.moveTo(i, 0); ctx.lineTo(i + 30, 128); ctx.stroke();
      }
      return new THREE.CanvasTexture(c);
    }

    function makeSoftCircleTexture(innerColor, outerColor) {
      const c = document.createElement('canvas');
      c.width = 64; c.height = 64;
      const ctx = c.getContext('2d');
      const g = ctx.createRadialGradient(32, 32, 2, 32, 32, 30);
      g.addColorStop(0, innerColor);
      g.addColorStop(1, outerColor);
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, 64, 64);
      return new THREE.CanvasTexture(c);
    }

    const meatTex = makeMeatTexture();
    const fatTex = makeFatTexture();

    // Churrasqueira Firebox
    const grillGroup = new THREE.Group();
    scene.add(grillGroup);

    const boxMat = new THREE.MeshStandardMaterial({
      color: 0x1e1917, roughness: 0.85, metalness: 0.35
    });
    const base = new THREE.Mesh(new THREE.BoxGeometry(5.6, 0.4, 3.2), boxMat);
    base.position.y = -0.1;
    base.receiveShadow = true;
    grillGroup.add(base);

    const wallGeoLong = new THREE.BoxGeometry(5.6, 0.9, 0.22);
    const backWall = new THREE.Mesh(wallGeoLong, boxMat);
    backWall.position.set(0, 0.45, -1.5);
    grillGroup.add(backWall);

    const frontWall = new THREE.Mesh(new THREE.BoxGeometry(5.6, 0.55, 0.22), boxMat);
    frontWall.position.set(0, 0.28, 1.5);
    grillGroup.add(frontWall);

    const wallGeoSide = new THREE.BoxGeometry(0.22, 0.9, 3.2);
    const leftWall = new THREE.Mesh(wallGeoSide, boxMat);
    leftWall.position.set(-2.7, 0.45, 0);
    grillGroup.add(leftWall);

    const rightWall = new THREE.Mesh(wallGeoSide, boxMat);
    rightWall.position.set(2.7, 0.45, 0);
    grillGroup.add(rightWall);

    // Glowing Charcoal Coals
    const coals = [];
    const coalGeo = new THREE.DodecahedronGeometry(0.22, 0);
    for (let i = 0; i < 48; i++) {
      const mat = new THREE.MeshStandardMaterial({
        color: 0x1a0c08,
        emissive: new THREE.Color(0xff3b00),
        emissiveIntensity: 0.6 + Math.random() * 0.9,
        roughness: 0.9,
      });
      const coal = new THREE.Mesh(coalGeo, mat);
      coal.position.set(
        (Math.random() - 0.5) * 4.7,
        0.15 + Math.random() * 0.14,
        (Math.random() - 0.5) * 2.4
      );
      coal.scale.set(0.8 + Math.random() * 0.8, 0.5 + Math.random() * 0.5, 0.8 + Math.random() * 0.7);
      coal.rotation.set(Math.random() * 3, Math.random() * 3, Math.random() * 3);
      coal.userData.phase = Math.random() * Math.PI * 2;
      grillGroup.add(coal);
      coals.push(coal);
    }

    // Metallic Steel Grill Bars
    const steelMat = new THREE.MeshStandardMaterial({
      color: 0xb8bcc2, metalness: 0.92, roughness: 0.22
    });
    const barGeo = new THREE.CylinderGeometry(0.03, 0.03, 2.8, 10);
    for (let x = -2.35; x <= 2.35; x += 0.24) {
      const bar = new THREE.Mesh(barGeo, steelMat);
      bar.rotation.x = Math.PI / 2;
      bar.position.set(x, 0.82, 0);
      bar.castShadow = true;
      grillGroup.add(bar);
    }

    // Picanha (Curved rump cap + golden fat layer)
    const picanhaGroup = new THREE.Group();
    picanhaGroup.position.set(-0.95, 1.02, 0.1);
    const meatMat = new THREE.MeshStandardMaterial({
      map: meatTex, roughness: 0.36, metalness: 0.08
    });
    const fatMat = new THREE.MeshStandardMaterial({
      map: fatTex, roughness: 0.25, metalness: 0.12
    });
    const picanhaBody = new THREE.Mesh(new THREE.SphereGeometry(0.75, 24, 18), meatMat);
    picanhaBody.scale.set(1.45, 0.42, 0.92);
    picanhaBody.castShadow = true;
    picanhaGroup.add(picanhaBody);

    const picanhaFat = new THREE.Mesh(new THREE.SphereGeometry(0.73, 24, 16, 0, Math.PI * 2, 0, Math.PI * 0.48), fatMat);
    picanhaFat.scale.set(1.43, 0.35, 0.9);
    picanhaFat.position.y = 0.09;
    picanhaFat.castShadow = true;
    picanhaGroup.add(picanhaFat);
    grillGroup.add(picanhaGroup);

    // Costela / Bife on the right
    const costela = new THREE.Mesh(new THREE.BoxGeometry(1.3, 0.32, 0.85), meatMat);
    costela.position.set(1.15, 1.0, 0.35);
    costela.rotation.y = -0.22;
    costela.castShadow = true;
    grillGroup.add(costela);

    // Rotating Skewer with Linguicas Toscanas
    const skewerGroup = new THREE.Group();
    skewerGroup.position.set(0.2, 1.28, -0.78);
    const skewerRod = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 5.8, 8), steelMat);
    skewerRod.rotation.z = Math.PI / 2;
    skewerGroup.add(skewerRod);

    const sausageMat = new THREE.MeshStandardMaterial({
      color: 0xb84028, roughness: 0.32, metalness: 0.08
    });
    for (let sx = -1.4; sx <= 1.4; sx += 0.7) {
      const sausage = new THREE.Mesh(new THREE.CapsuleGeometry(0.14, 0.34, 8, 14), sausageMat);
      sausage.position.set(sx, 0, 0);
      sausage.rotation.z = Math.PI / 2 + (Math.random() - 0.5) * 0.25;
      sausage.castShadow = true;
      skewerGroup.add(sausage);
    }
    grillGroup.add(skewerGroup);

    // Smoke & Ember Sparks Particle Systems
    const smokeCount = 55;
    const smokePos = new Float32Array(smokeCount * 3);
    const smokeVel = [];
    for (let i = 0; i < smokeCount; i++) {
      smokePos[i * 3] = (Math.random() - 0.5) * 4.2;
      smokePos[i * 3 + 1] = 0.7 + Math.random() * 3.0;
      smokePos[i * 3 + 2] = (Math.random() - 0.5) * 2.0;
      smokeVel.push(0.008 + Math.random() * 0.012);
    }
    const smokeGeo = new THREE.BufferGeometry();
    smokeGeo.setAttribute('position', new THREE.BufferAttribute(smokePos, 3));
    const smokeMat = new THREE.PointsMaterial({
      size: 0.95,
      map: makeSoftCircleTexture('rgba(220,210,205,0.28)', 'rgba(220,210,205,0)'),
      transparent: true,
      depthWrite: false,
    });
    const smokePoints = new THREE.Points(smokeGeo, smokeMat);
    grillGroup.add(smokePoints);

    const sparkCount = 45;
    const sparkPos = new Float32Array(sparkCount * 3);
    const sparkVel = [];
    for (let i = 0; i < sparkCount; i++) {
      sparkPos[i * 3] = (Math.random() - 0.5) * 4.4;
      sparkPos[i * 3 + 1] = 0.2 + Math.random() * 2.5;
      sparkPos[i * 3 + 2] = (Math.random() - 0.5) * 2.2;
      sparkVel.push(0.015 + Math.random() * 0.025);
    }
    const sparkGeo = new THREE.BufferGeometry();
    sparkGeo.setAttribute('position', new THREE.BufferAttribute(sparkPos, 3));
    const sparkMat = new THREE.PointsMaterial({
      size: 0.14,
      map: makeSoftCircleTexture('rgba(255,210,80,1)', 'rgba(255,80,0,0)'),
      transparent: true,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
    });
    const sparkPoints = new THREE.Points(sparkGeo, sparkMat);
    grillGroup.add(sparkPoints);

    // Interactive Controls (Drag Orbit + Flip Meat + Stoke Fire)
    let isDragging = false, prevX = 0, targetRotY = 0.15, currentRotY = 0.15;
    let targetFlip = 0, currentFlip = 0, fireBoost = 0;

    wrap.addEventListener('pointerdown', (e) => { isDragging = true; prevX = e.clientX; });
    window.addEventListener('pointerup', () => { isDragging = false; });
    window.addEventListener('pointermove', (e) => {
      if (!isDragging) return;
      targetRotY += (e.clientX - prevX) * 0.008;
      prevX = e.clientX;
    });

    const btnFlip = document.getElementById('btnFlipMeat');
    if (btnFlip) btnFlip.addEventListener('click', () => { targetFlip += Math.PI; });

    const btnStoke = document.getElementById('btnStokeFire');
    if (btnStoke) btnStoke.addEventListener('click', () => { fireBoost = 1.8; });

    window.addEventListener('resize', () => {
      if (!wrap.clientWidth || !wrap.clientHeight) return;
      camera.aspect = wrap.clientWidth / wrap.clientHeight;
      camera.updateProjectionMatrix();
      renderer.setSize(wrap.clientWidth, wrap.clientHeight);
    });

    const clock = new THREE.Clock();
    function animate() {
      requestAnimationFrame(animate);
      const t = clock.getElapsedTime();

      fireBoost = Math.max(0, fireBoost - 0.02);
      currentRotY += (targetRotY - currentRotY) * 0.08;
      grillGroup.rotation.y = currentRotY + Math.sin(t * 0.35) * 0.06;

      currentFlip += (targetFlip - currentFlip) * 0.1;
      picanhaGroup.rotation.z = currentFlip;
      picanhaGroup.position.y = 1.02 + Math.sin(t * 9) * 0.012;
      costela.position.y = 1.0 + Math.cos(t * 8) * 0.01;
      skewerGroup.rotation.x = t * 0.85;

      // Flickering firelights & coals
      fireLight1.intensity = 5.0 + Math.sin(t * 11) * 1.1 + fireBoost * 3.5;
      fireLight2.intensity = 4.0 + Math.cos(t * 13) * 0.9 + fireBoost * 3.0;
      for (const coal of coals) {
        coal.material.emissiveIntensity = 0.65 + Math.sin(t * 3 + coal.userData.phase) * 0.35 + fireBoost * 0.8;
      }

      // Update smoke & sparks
      const sp = smokeGeo.attributes.position.array;
      for (let i = 0; i < smokeCount; i++) {
        sp[i * 3 + 1] += smokeVel[i];
        sp[i * 3] += Math.sin(t * 1.5 + i) * 0.004;
        if (sp[i * 3 + 1] > 3.9) {
          sp[i * 3 + 1] = 0.7;
          sp[i * 3] = (Math.random() - 0.5) * 4.2;
        }
      }
      smokeGeo.attributes.position.needsUpdate = true;

      const ep = sparkGeo.attributes.position.array;
      for (let i = 0; i < sparkCount; i++) {
        ep[i * 3 + 1] += sparkVel[i] * (1 + fireBoost);
        ep[i * 3] += Math.cos(t * 4 + i) * 0.007;
        if (ep[i * 3 + 1] > 3.4) {
          ep[i * 3 + 1] = 0.25;
          ep[i * 3] = (Math.random() - 0.5) * 4.4;
        }
      }
      sparkGeo.attributes.position.needsUpdate = true;

      renderer.render(scene, camera);
    }
    animate();
  })();
</script>
"""
