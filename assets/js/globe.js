/* ============================================================
   ZS Exports - Imports
   Hero globe: textured earth + gold trade arcs + HTML labels
   Requires: THREE (r128), bundled at /assets/vendor/three.min.js
   ============================================================ */
(function () {
  "use strict";

  var host = document.getElementById("zsGlobe");
  if (!host || typeof THREE === "undefined") return;

  var fallback = document.getElementById("zsGlobeFallback");
  var layer = document.getElementById("zsLabels");
  var REDUCED =
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------------- markets ---------------- */
  // [name, lon, lat, priority]  — lower priority number wins a label collision
  var HUB = { name: "India", lon: 78.5, lat: 21.5 };
  var MARKETS = [
    { name: "United States", lon: -95, lat: 39, p: 1 },
    { name: "Canada", lon: -104, lat: 56, p: 3 },
    { name: "United Kingdom", lon: -1.8, lat: 53.5, p: 1 },
    { name: "Germany", lon: 10.4, lat: 51.2, p: 2 },
    { name: "Netherlands", lon: 5.6, lat: 52.4, p: 5 },
    { name: "France", lon: 2.4, lat: 46.8, p: 5 },
    { name: "UAE", lon: 54.2, lat: 24.2, p: 1 },
    { name: "Saudi Arabia", lon: 45.1, lat: 24.5, p: 4 },
    { name: "Singapore", lon: 103.8, lat: 1.4, p: 1 },
    { name: "Malaysia", lon: 101.8, lat: 4.2, p: 6 },
    { name: "Japan", lon: 138.3, lat: 36.3, p: 2 },
    { name: "Australia", lon: 134, lat: -25, p: 1 }
  ];

  /* ---------------- helpers ---------------- */
  function toVec(lon, lat, r) {
    var phi = ((90 - lat) * Math.PI) / 180;
    var theta = ((lon + 180) * Math.PI) / 180;
    return new THREE.Vector3(
      -r * Math.sin(phi) * Math.cos(theta),
      r * Math.cos(phi),
      r * Math.sin(phi) * Math.sin(theta)
    );
  }

  /* ---------------- renderer ---------------- */
  var W = host.clientWidth || 560;
  var H = host.clientHeight || 560;
  var renderer;
  try {
    renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  } catch (e) {
    return; // keep CSS fallback
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.setSize(W, H);
  renderer.outputEncoding = THREE.sRGBEncoding;
  host.insertBefore(renderer.domElement, host.firstChild);
  if (fallback) fallback.style.display = "none";

  var scene = new THREE.Scene();
  var camera = new THREE.PerspectiveCamera(32, W / H, 0.1, 100);
  camera.position.set(0, 0, 9.5);

  var globe = new THREE.Group();
  globe.rotation.z = -0.28; // axial tilt
  globe.rotation.x = 0.18;
  globe.rotation.y = -2.94; // start with India facing the camera
  scene.add(globe);

  var R = 2.2;

  /* ---------------- earth ---------------- */
  var loader = new THREE.TextureLoader();
  function tex(src) {
    var t = loader.load(src);
    t.encoding = THREE.sRGBEncoding;
    return t;
  }

  var uniforms = {
    dayMap: { value: tex("assets/img/earth-day.jpg") },
    nightMap: { value: tex("assets/img/earth-lights.png") },
    specMap: { value: tex("assets/img/earth-spec.jpg") },
    sunDir: { value: new THREE.Vector3(-0.72, 0.42, -0.22).normalize() }
  };

  var earth = new THREE.Mesh(
    new THREE.SphereGeometry(R, 96, 96),
    new THREE.ShaderMaterial({
      uniforms: uniforms,
      vertexShader: [
        "varying vec2 vUv;",
        "varying vec3 vN;",
        "varying vec3 vP;",
        "void main(){",
        "  vUv = uv;",
        "  vN = normalize(normalMatrix * normal);",
        "  vec4 mv = modelViewMatrix * vec4(position,1.0);",
        "  vP = mv.xyz;",
        "  gl_Position = projectionMatrix * mv;",
        "}"
      ].join("\n"),
      fragmentShader: [
        "uniform sampler2D dayMap;",
        "uniform sampler2D nightMap;",
        "uniform sampler2D specMap;",
        "uniform vec3 sunDir;",
        "varying vec2 vUv;",
        "varying vec3 vN;",
        "varying vec3 vP;",
        "void main(){",
        "  vec3 N = normalize(vN);",
        "  float lambert = dot(N, sunDir);",
        // soft terminator
        "  float dayAmt = smoothstep(-0.22, 0.34, lambert);",
        "  vec3 day = texture2D(dayMap, vUv).rgb;",
        "  vec3 night = texture2D(nightMap, vUv).rgb;",
        // keep the lit side restrained so the page stays dark and premium
        "  day *= (0.20 + 0.62 * max(lambert, 0.0));",
        // warm the city lights slightly toward the brand gold
        "  night *= vec3(1.28, 1.06, 0.62);",
        "  vec3 col = mix(night * 1.15, day, dayAmt);",
        // ocean specular highlight on the lit side only
        "  float ocean = 1.0 - texture2D(specMap, vUv).r;",
        "  vec3 V = normalize(-vP);",
        "  vec3 Hv = normalize(sunDir + V);",
        "  float spec = pow(max(dot(N, Hv), 0.0), 26.0) * ocean * dayAmt * 0.55;",
        "  col += vec3(0.95, 0.86, 0.62) * spec;",
        // gold fresnel edge
        "  float fres = pow(1.0 - max(dot(N, V), 0.0), 3.0);",
        "  col += vec3(0.78, 0.62, 0.24) * fres * 0.30;",
        "  gl_FragColor = vec4(col, 1.0);",
        "}"
      ].join("\n")
    })
  );
  globe.add(earth);

  /* ---------------- clouds ---------------- */
  var clouds = new THREE.Mesh(
    new THREE.SphereGeometry(R * 1.008, 64, 64),
    new THREE.MeshBasicMaterial({
      map: tex("assets/img/earth-clouds.png"),
      transparent: true,
      opacity: 0.09,
      blending: THREE.AdditiveBlending,
      depthWrite: false
    })
  );
  globe.add(clouds);

  /* ---------------- atmosphere halo ---------------- */
  var atmo = new THREE.Mesh(
    new THREE.SphereGeometry(R * 1.35, 64, 64),
    new THREE.ShaderMaterial({
      transparent: true,
      side: THREE.BackSide,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
      vertexShader:
        "varying vec3 vN; void main(){ vN = normalize(normalMatrix * normal);" +
        " gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }",
      fragmentShader:
        "varying vec3 vN; void main(){" +
        " float d = dot(normalize(vN), vec3(0.0,0.0,1.0));" +
        // screen radius of this fragment, expressed in earth radii
        " float u = sqrt(max(0.0, 1.0 - d * d)) * 1.35;" +
        // soft gaussian ring sitting just outside the planet edge
        " float g = exp(-pow((u - 1.015) / 0.135, 2.0));" +
        " gl_FragColor = vec4(0.86, 0.70, 0.30, 1.0) * g * 0.72; }"
    })
  );
  scene.add(atmo);

  /* ---------------- trade arcs ---------------- */
  var arcs = [];
  var hubVec = toVec(HUB.lon, HUB.lat, R);

  MARKETS.forEach(function (m) {
    var a = hubVec.clone();
    var b = toVec(m.lon, m.lat, R);

    var mid = a.clone().add(b).multiplyScalar(0.5);
    var lift = 1 + Math.min(a.distanceTo(b) * 0.20, 0.26);
    mid.setLength(R * lift);

    var curve = new THREE.QuadraticBezierCurve3(a, mid, b);

    globe.add(
      new THREE.Mesh(
        new THREE.TubeGeometry(curve, 90, 0.0078, 6, false),
        new THREE.MeshBasicMaterial({
          color: 0xd9a32e,
          transparent: true,
          opacity: 0.92
        })
      )
    );

    // destination node
    var node = new THREE.Mesh(
      new THREE.SphereGeometry(0.024, 12, 12),
      new THREE.MeshBasicMaterial({ color: 0xf0dda2 })
    );
    node.position.copy(b);
    globe.add(node);

    // travelling pulse
    var pulse = new THREE.Mesh(
      new THREE.SphereGeometry(0.022, 10, 10),
      new THREE.MeshBasicMaterial({ color: 0xfff0c4, transparent: true, opacity: 0.95 })
    );
    globe.add(pulse);

    m.node = node;
    m.anchor = b;
    arcs.push({
      curve: curve,
      pulse: pulse,
      t: Math.random(),
      speed: 0.0020 + Math.random() * 0.0022
    });
  });

  // hub marker + ring
  var hubDot = new THREE.Mesh(
    new THREE.SphereGeometry(0.042, 16, 16),
    new THREE.MeshBasicMaterial({ color: 0xffe6a8 })
  );
  hubDot.position.copy(hubVec);
  globe.add(hubDot);

  var hubRing = new THREE.Mesh(
    new THREE.RingGeometry(0.075, 0.088, 40),
    new THREE.MeshBasicMaterial({
      color: 0xd4a93a,
      transparent: true,
      opacity: 0.8,
      side: THREE.DoubleSide,
      depthWrite: false
    })
  );
  hubRing.position.copy(hubVec);
  hubRing.lookAt(hubVec.clone().multiplyScalar(2));
  globe.add(hubRing);

  /* ---------------- HTML labels ---------------- */
  var labels = [];
  if (layer) {
    var all = MARKETS.concat([{ name: HUB.name, lon: HUB.lon, lat: HUB.lat, p: 0, hub: true }]);
    all.forEach(function (m) {
      var el = document.createElement("div");
      el.className = "zs__label" + (m.hub ? " zs__label--hub" : "");
      el.textContent = m.name;
      layer.appendChild(el);
      labels.push({
        el: el,
        p: m.p,
        hub: !!m.hub,
        pos: toVec(m.lon, m.lat, R * (m.hub ? 1.02 : 1.015))
      });
    });
    labels.sort(function (a, b) {
      return a.p - b.p;
    });
  }

  var _v = new THREE.Vector3();
  var _n = new THREE.Vector3();
  var _c = new THREE.Vector3();

  function placeLabels(w, h) {
    if (!labels.length) return;
    var boxes = [];

    for (var i = 0; i < labels.length; i++) {
      var L = labels[i];

      _v.copy(L.pos).applyMatrix4(globe.matrixWorld);
      _n.copy(_v).normalize();
      _c.copy(camera.position).sub(_v).normalize();

      // hide anything on the far side of the sphere
      if (_n.dot(_c) < 0.18) {
        L.el.classList.remove("is-on");
        continue;
      }

      var s = _v.clone().project(camera);
      var x = (s.x * 0.5 + 0.5) * w;
      var y = (-s.y * 0.5 + 0.5) * h - (L.hub ? 16 : 12);

      // screen-space collision: higher-priority labels claim their space first
      var bw = L.el.offsetWidth || L.el.textContent.length * 7;
      var bh = L.el.offsetHeight || 16;
      x = Math.max(bw / 2 + 4, Math.min(w - bw / 2 - 4, x));
      y = Math.max(bh + 4, y);
      var box = { x1: x - bw / 2, x2: x + bw / 2, y1: y - bh, y2: y + 4 };

      var clash = false;
      for (var j = 0; j < boxes.length; j++) {
        var o = boxes[j];
        if (box.x1 < o.x2 && box.x2 > o.x1 && box.y1 < o.y2 && box.y2 > o.y1) {
          clash = true;
          break;
        }
      }
      if (clash) {
        L.el.classList.remove("is-on");
        continue;
      }

      boxes.push(box);
      L.el.style.left = x + "px";
      L.el.style.top = y + "px";
      L.el.classList.add("is-on");
    }
  }

  /* ---------------- drag to spin ---------------- */
  var canvas = renderer.domElement;
  var dragging = false;
  var lastX = 0;
  var lastY = 0;
  var velY = 0.0014;
  var IDLE = 0.0014;

  canvas.addEventListener("pointerdown", function (e) {
    dragging = true;
    lastX = e.clientX;
    lastY = e.clientY;
    canvas.classList.add("is-drag");
    canvas.setPointerCapture && canvas.setPointerCapture(e.pointerId);
  });

  window.addEventListener("pointermove", function (e) {
    if (!dragging) return;
    velY = (e.clientX - lastX) * 0.0042;
    globe.rotation.y += velY;
    globe.rotation.x = Math.max(
      -0.6,
      Math.min(0.6, globe.rotation.x + (e.clientY - lastY) * 0.0028)
    );
    lastX = e.clientX;
    lastY = e.clientY;
  });

  window.addEventListener("pointerup", function () {
    dragging = false;
    canvas.classList.remove("is-drag");
  });

  /* ---------------- resize ---------------- */
  function resize() {
    var w = host.clientWidth;
    var h = host.clientHeight;
    if (!w || !h) return;
    W = w;
    H = h;
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    renderer.setSize(w, h);
  }
  window.addEventListener("resize", resize);

  /* ---------------- loop ---------------- */
  var visible = true;
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(
      function (en) {
        visible = en[0].isIntersecting;
      },
      { threshold: 0 }
    ).observe(host);
  }

  function tick() {
    requestAnimationFrame(tick);
    if (!visible) return;

    if (!dragging) {
      velY += (IDLE - velY) * 0.045; // ease back to idle spin
      globe.rotation.y += velY;
    }

    clouds.rotation.y += 0.00028;

    if (!REDUCED) {
      for (var i = 0; i < arcs.length; i++) {
        var a = arcs[i];
        a.t += a.speed;
        if (a.t > 1) a.t = 0;
        a.pulse.position.copy(a.curve.getPoint(a.t));
        a.pulse.scale.setScalar(0.5 + Math.sin(a.t * Math.PI) * 0.75);
      }
    }

    globe.updateMatrixWorld();
    renderer.render(scene, camera);
    placeLabels(W, H);
  }

  resize();
  tick();
})();
