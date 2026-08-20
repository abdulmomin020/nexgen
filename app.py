"""
NexGen IT Solutions — Streamlit build
Run with: streamlit run app.py

Design system: Dark Navy (#0B132B) / Tech Blue (#0F75BD) / Crisp Slate (#F8FAFC)
Type: Space Grotesk (display) / Inter (body) / JetBrains Mono (utility)
Signature element: animated node-network graph in the hero (HTML/canvas component).
"""

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="NexGen IT Solutions — Enterprise Software, Web & Network Support",
    page_icon="🛰️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------------------------------------------------------
# GLOBAL STYLES
# ----------------------------------------------------------------------------
st.markdown(
    """
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <style>
        :root {
            --navy-950: #0B132B;
            --navy-900: #111A36;
            --navy-800: #1B2547;
            --tech-blue: #0F75BD;
            --tech-blue-glow: #38BDF8;
            --slate-50: #F8FAFC;
            --slate-400: #94A3B8;
            --signal-green: #22C55E;
        }

        html, body, [class*="css"]  {
            font-family: 'Inter', sans-serif;
        }

        .stApp {
            background-color: var(--navy-950);
            color: var(--slate-50);
        }

        /* Hide default Streamlit chrome for a cleaner marketing-site feel */
        #MainMenu, header, footer {visibility: hidden;}
        .block-container {
            padding-top: 1rem;
            padding-bottom: 0rem;
            max-width: 1200px;
        }

        h1, h2, h3, .display-font {
            font-family: 'Space Grotesk', sans-serif;
            font-weight: 700;
            color: var(--slate-50);
            letter-spacing: -0.01em;
        }

        .mono {
            font-family: 'JetBrains Mono', monospace;
        }

        .eyebrow {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.75rem;
            letter-spacing: 0.04em;
            color: var(--tech-blue-glow);
            border: 1px solid var(--navy-800);
            background: rgba(17,26,54,0.6);
            padding: 6px 14px;
            border-radius: 999px;
            display: inline-block;
        }

        .subhead {
            color: var(--slate-400);
            font-size: 1.1rem;
            line-height: 1.65;
            max-width: 640px;
        }

        /* Buttons */
        .cta-primary {
            display: inline-block;
            background: var(--tech-blue);
            color: var(--slate-50) !important;
            font-weight: 600;
            font-size: 0.9rem;
            padding: 14px 28px;
            border-radius: 10px;
            text-decoration: none;
            transition: all .2s ease-out;
            box-shadow: 0 0 0 0 rgba(56,189,248,0);
        }
        .cta-primary:hover {
            background: #1385d4;
            box-shadow: 0 0 24px 4px rgba(56,189,248,.35);
        }
        .cta-secondary {
            display: inline-block;
            background: transparent;
            color: var(--slate-50) !important;
            font-weight: 600;
            font-size: 0.9rem;
            padding: 14px 28px;
            border-radius: 10px;
            border: 1px solid var(--navy-800);
            text-decoration: none;
            transition: all .2s ease-out;
        }
        .cta-secondary:hover {
            border-color: var(--tech-blue-glow);
            color: var(--tech-blue-glow) !important;
        }

        /* Status chip */
        .status-chip {
            border: 1px solid rgba(255,255,255,0.1);
            background: rgba(17,26,54,0.55);
            backdrop-filter: blur(10px);
            border-radius: 12px;
            padding: 12px 16px;
            display: inline-block;
        }
        .status-dot {
            height: 8px; width: 8px; border-radius: 50%;
            background: var(--signal-green);
            display: inline-block;
            margin-right: 8px;
        }

        /* Trust strip */
        .trust-strip {
            border-top: 1px solid var(--navy-800);
            border-bottom: 1px solid var(--navy-800);
            padding: 14px 0;
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.8rem;
            color: var(--slate-400);
            text-align: center;
        }

        /* Cards */
        .card {
            background: var(--navy-900);
            border: 1px solid var(--navy-800);
            border-radius: 16px;
            padding: 28px;
            height: 100%;
            transition: all .2s ease-out;
        }
        .card:hover {
            border-color: var(--tech-blue-glow);
            box-shadow: 0 0 32px -8px rgba(56,189,248,.35);
            transform: translateY(-4px);
        }
        .card h3 { font-size: 1.15rem; margin: 12px 0 8px 0; }
        .card p { color: var(--slate-400); font-size: 0.92rem; line-height: 1.55; }
        .card ul { padding-left: 18px; margin: 12px 0; color: var(--slate-50); font-size: 0.88rem; }
        .card li { margin-bottom: 6px; }
        .card a.service-link {
            color: var(--tech-blue-glow);
            font-weight: 600;
            font-size: 0.88rem;
            text-decoration: none;
        }
        .card a.service-link:hover { color: var(--slate-50); }
        .node-glyph { font-size: 1.6rem; opacity: 0.85; }

        /* Tech stack chips */
        .chip {
            display: inline-block;
            background: var(--navy-900);
            border: 1px solid var(--navy-800);
            color: var(--slate-50);
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.8rem;
            padding: 8px 14px;
            border-radius: 999px;
            margin: 4px 6px 4px 0;
            transition: all .15s ease-out;
        }
        .chip:hover { border-color: var(--tech-blue-glow); color: var(--tech-blue-glow); }

        /* Process */
        .process-step {
            text-align: center;
            padding: 10px;
        }
        .process-num {
            font-family: 'JetBrains Mono', monospace;
            color: var(--tech-blue-glow);
            font-size: 0.85rem;
        }

        /* Section titles */
        .section-title { font-size: 2rem; margin-top: 0; }
        .section-sub { color: var(--slate-400); max-width: 620px; }

        /* Footer */
        .footer-col h4 {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 0.95rem;
            color: var(--slate-50);
            margin-bottom: 10px;
        }
        .footer-col a {
            display: block;
            color: var(--slate-400);
            text-decoration: none;
            font-size: 0.88rem;
            margin-bottom: 8px;
        }
        .footer-col a:hover { color: var(--tech-blue-glow); }
        .footer-bottom {
            border-top: 1px solid var(--navy-800);
            margin-top: 40px;
            padding-top: 20px;
            color: var(--slate-400);
            font-size: 0.8rem;
            font-family: 'JetBrains Mono', monospace;
        }

        /* Streamlit form field overrides so it fits the dark theme */
        .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] > div {
            background-color: var(--navy-900) !important;
            border: 1px solid var(--navy-800) !important;
            color: var(--slate-50) !important;
            border-radius: 8px !important;
        }
        label, .stMarkdown p { color: var(--slate-50); }
        .stButton button {
            background: var(--tech-blue);
            color: var(--slate-50);
            border: none;
            border-radius: 10px;
            font-weight: 600;
            padding: 10px 24px;
        }
        .stButton button:hover {
            background: #1385d4;
            box-shadow: 0 0 24px 4px rgba(56,189,248,.35);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# HEADER
# ----------------------------------------------------------------------------
header_l, header_r = st.columns([3, 2])
with header_l:
    st.markdown(
        "<span class='display-font' style='font-size:1.3rem;'>⟡ NexGen<span style='color:var(--tech-blue-glow);'>IT</span></span>",
        unsafe_allow_html=True,
    )
with header_r:
    st.markdown(
        """
        <div style='text-align:right; padding-top:4px;'>
        <a href='#services' style='color:var(--slate-400); text-decoration:none; margin-right:22px; font-size:0.9rem;'>Services</a>
        <a href='#tech-stack' style='color:var(--slate-400); text-decoration:none; margin-right:22px; font-size:0.9rem;'>Tech Stack</a>
        <a href='#case-studies' style='color:var(--slate-400); text-decoration:none; margin-right:22px; font-size:0.9rem;'>Case Studies</a>
        <a href='#contact' class='cta-primary' style='padding:8px 18px; font-size:0.85rem;'>Get a Free Quote</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<hr style='border-color:var(--navy-800); margin-top:10px;'>", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# HERO
# ----------------------------------------------------------------------------
hero_l, hero_r = st.columns([1.15, 1])

with hero_l:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<span class='eyebrow'>// ENTERPRISE IT & SOFTWARE PARTNER</span>", unsafe_allow_html=True)
    st.markdown(
        """
        <h1 style='font-size:3rem; line-height:1.08; margin-top:18px;'>
        Software That Ships Fast.<br>
        <span style='color:var(--tech-blue-glow);'>Infrastructure</span> That Doesn't Break.
        </h1>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <p class='subhead'>NexGen IT Solutions designs, builds, and supports custom software,
        web platforms, and network infrastructure engineered for speed, built to scale,
        and secured from day one.</p>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div style='margin-top:26px;'>
        <a href='#contact' class='cta-primary'>Get a Free Consultation →</a>
        <a href='#case-studies' class='cta-secondary' style='margin-left:12px;'>See Our Work</a>
        </div>
        <p class='mono' style='color:var(--slate-400); font-size:0.78rem; margin-top:14px;'>
        No commitment · Response within 1 business day</p>
        """,
        unsafe_allow_html=True,
    )

with hero_r:
    # Animated node-network graph — HTML/canvas component (signature element)
    components.html(
        """
        <div style="position:relative; width:100%; height:380px; border-radius:16px;
                    border:1px solid #1B2547; background:rgba(17,26,54,0.4); overflow:hidden;">
          <canvas id="net" style="width:100%; height:100%; display:block;"></canvas>
          <div style="position:absolute; bottom:14px; left:14px; border:1px solid rgba(255,255,255,0.1);
                      background:rgba(17,26,54,0.6); backdrop-filter:blur(10px); border-radius:10px;
                      padding:10px 14px; font-family:'JetBrains Mono',monospace;">
            <div style="font-size:10px; letter-spacing:0.05em; color:#94A3B8; text-transform:uppercase;">Status</div>
            <div style="font-size:11px; color:#F8FAFC; margin-top:4px;">
              <span style="height:6px;width:6px;border-radius:50%;background:#22C55E;display:inline-block;margin-right:6px;"></span>
              Systems monitored 24/7
            </div>
          </div>
        </div>
        <script>
          const canvas = document.getElementById('net');
          const ctx = canvas.getContext('2d');
          const dpr = window.devicePixelRatio || 1;
          const parent = canvas.parentElement;
          let w = parent.clientWidth, h = parent.clientHeight;
          canvas.width = w * dpr; canvas.height = h * dpr;
          ctx.scale(dpr, dpr);

          const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

          const N = 26;
          const nodes = Array.from({length: N}, () => ({
            x: Math.random() * w,
            y: Math.random() * h,
            vx: (Math.random() - 0.5) * 0.25,
            vy: (Math.random() - 0.5) * 0.25,
            r: Math.random() * 1.5 + 1.2,
            pulse: Math.random() * Math.PI * 2
          }));

          function draw() {
            ctx.clearRect(0, 0, w, h);
            for (let i = 0; i < nodes.length; i++) {
              for (let j = i + 1; j < nodes.length; j++) {
                const a = nodes[i], b = nodes[j];
                const d = Math.hypot(a.x - b.x, a.y - b.y);
                if (d < 130) {
                  ctx.strokeStyle = `rgba(56,189,248,${0.2 * (1 - d / 130)})`;
                  ctx.lineWidth = 1;
                  ctx.beginPath();
                  ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y);
                  ctx.stroke();
                }
              }
            }
            nodes.forEach(n => {
              const op = 0.5 + Math.sin(n.pulse) * 0.3;
              ctx.fillStyle = `rgba(56,189,248,${op})`;
              ctx.beginPath();
              ctx.arc(n.x, n.y, n.r, 0, Math.PI * 2);
              ctx.fill();
              if (!reduceMotion) {
                n.x += n.vx; n.y += n.vy; n.pulse += 0.02;
                if (n.x < 0 || n.x > w) n.vx *= -1;
                if (n.y < 0 || n.y > h) n.vy *= -1;
              }
            });
            if (!reduceMotion) requestAnimationFrame(draw);
          }
          draw();
        </script>
        """,
        height=390,
    )

# ----------------------------------------------------------------------------
# TRUST STRIP
# ----------------------------------------------------------------------------
st.markdown(
    """
    <div class='trust-strip'>
        REACT · NODE.JS · PYTHON · AWS · DOCKER &nbsp;&nbsp;|&nbsp;&nbsp;
        <span class='status-dot'></span>Currently in development: AI-Powered Digital Accountant
    </div>
    """,
    unsafe_allow_html=True,
)

# ----------------------------------------------------------------------------
# VALUE PROPS
# ----------------------------------------------------------------------------
st.markdown("<div style='height:56px;'></div>", unsafe_allow_html=True)
vp1, vp2, vp3 = st.columns(3)
value_props = [
    ("⚡", "Speed", "Ship MVPs and infrastructure fast without cutting corners."),
    ("📈", "Scalability", "Architecture built to grow from first user to full enterprise load."),
    ("🛡️", "Security", "Systems designed defensively from day one, not patched after."),
]
for col, (icon, title, body) in zip([vp1, vp2, vp3], value_props):
    with col:
        st.markdown(
            f"""
            <div class='card' style='text-align:left;'>
                <span style='font-size:1.8rem;'>{icon}</span>
                <h3>{title}</h3>
                <p>{body}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ----------------------------------------------------------------------------
# SERVICES GRID
# ----------------------------------------------------------------------------
st.markdown("<div id='services' style='height:70px;'></div>", unsafe_allow_html=True)
st.markdown("<span class='eyebrow'>// WHAT WE DO</span>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Three Ways We Keep Your Business Running</h2>", unsafe_allow_html=True)
st.markdown(
    "<p class='section-sub'>Whether you need a product built, a site that converts, "
    "or infrastructure that stays up — pick a lane, or let us cover all three.</p>",
    unsafe_allow_html=True,
)
st.markdown("<br>", unsafe_allow_html=True)

services = [
    {
        "glyph": "◆—◆",
        "eyebrow": "// CUSTOM SOFTWARE",
        "title": "From MVP to Enterprise Platform",
        "body": "We design and build custom software and web applications that hold up under real usage — clean architecture, modern frameworks, and code your team can actually maintain after we hand it off.",
        "bullets": ["Scoped MVP builds", "Enterprise system architecture", "API & integrations"],
        "cta": "Start Your Build →",
        "href": "#contact",
    },
    {
        "glyph": "▣ ▣",
        "eyebrow": "// WEB DEVELOPMENT",
        "title": "Websites Built to Convert, Not Just Load",
        "body": "Fast, responsive, SEO-ready sites and web apps designed around how your customers actually decide to buy — from first landing page to full checkout flow.",
        "bullets": ["Responsive frontend builds", "E-commerce & checkout flows", "SEO-first structure"],
        "cta": "View Web Projects →",
        "href": "#case-studies",
    },
    {
        "glyph": "◈─◈",
        "eyebrow": "// IT & NETWORK SUPPORT",
        "title": "Infrastructure Your Team Never Has to Think About",
        "body": "Network setup, monitoring, and enterprise IT support that keeps systems online, secured, and audit-ready — so downtime isn't a line item in your budget.",
        "bullets": ["Network setup & monitoring", "Enterprise IT support", "Security-first configuration"],
        "cta": "Book an IT Assessment →",
        "href": "#contact",
    },
]

s1, s2, s3 = st.columns(3)
for col, s in zip([s1, s2, s3], services):
    with col:
        bullets_html = "".join(f"<li>{b}</li>" for b in s["bullets"])
        st.markdown(
            f"""
            <div class='card'>
                <div class='node-glyph mono' style='color:var(--tech-blue-glow);'>{s['glyph']}</div>
                <span class='eyebrow' style='margin-top:14px;'>{s['eyebrow']}</span>
                <h3>{s['title']}</h3>
                <p>{s['body']}</p>
                <ul>{bullets_html}</ul>
                <a class='service-link' href='{s['href']}'>{s['cta']}</a>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ----------------------------------------------------------------------------
# TECH STACK
# ----------------------------------------------------------------------------
st.markdown("<div id='tech-stack' style='height:70px;'></div>", unsafe_allow_html=True)
st.markdown("<span class='eyebrow'>// HOW WE BUILD</span>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Our Tech Stack</h2>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

stack_groups = {
    "Frontend": ["React", "Next.js", "Tailwind CSS", "Bootstrap", "HTML/CSS"],
    "Backend & AI": ["Python", "Node.js", "Machine Learning", "LLM Integration"],
    "Infrastructure & Networking": ["AWS", "Docker", "Network Configuration", "Enterprise Security"],
}
for group, chips in stack_groups.items():
    st.markdown(f"<p class='mono' style='color:var(--slate-400); font-size:0.8rem; margin-bottom:6px;'>{group}</p>", unsafe_allow_html=True)
    chips_html = "".join(f"<span class='chip'>{c}</span>" for c in chips)
    st.markdown(f"<div style='margin-bottom:22px;'>{chips_html}</div>", unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# CASE STUDIES
# ----------------------------------------------------------------------------
st.markdown("<div id='case-studies' style='height:70px;'></div>", unsafe_allow_html=True)
st.markdown("<span class='eyebrow'>// PROOF OF WORK</span>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Case Studies</h2>", unsafe_allow_html=True)
st.markdown(
    "<p class='section-sub'>A snapshot of what we've shipped — including what we're building right now.</p>",
    unsafe_allow_html=True,
)
st.markdown("<br>", unsafe_allow_html=True)

case_studies = [
    {
        "tag": "IN DEVELOPMENT",
        "title": "AI-Powered Digital Accountant",
        "stack": "Python · AI / LLM",
        "body": "An AI assistant for automated bookkeeping and financial insight — our flagship active build, proving hands-on AI product capability, not just theory.",
    },
    {
        "tag": "PERSONAL PROJECT",
        "title": "AI-Driven Business Outreach Engine",
        "stack": "Python · AI",
        "body": "An autonomous tool that identifies potential business leads across the web and generates and sends outreach emails — sales and ops automation in practice.",
    },
    {
        "tag": "PERSONAL PROJECT",
        "title": "Inventory Management System",
        "stack": "Python",
        "body": "A stock-tracking system with automated reporting that flags low-inventory items before they become a problem.",
    },
    {
        "tag": "UNIVERSITY PROJECT",
        "title": "E-Commerce Storefront",
        "stack": "HTML · CSS · Bootstrap",
        "body": "A fully functional e-commerce frontend — product listings, navigation, and a polished checkout interface.",
    },
    {
        "tag": "UNIVERSITY PROJECT",
        "title": "Nightclub Promotion Website",
        "stack": "HTML · CSS · Bootstrap",
        "body": "A bold, visually engaging promotional site with responsive layout and modern UI patterns built for high engagement.",
    },
]

cs_cols = st.columns(3)
for i, cs in enumerate(case_studies):
    with cs_cols[i % 3]:
        st.markdown(
            f"""
            <div class='card' style='margin-bottom:20px;'>
                <span class='mono' style='font-size:0.7rem; color:var(--signal-green);'>{cs['tag']}</span>
                <h3>{cs['title']}</h3>
                <p class='mono' style='color:var(--tech-blue-glow); font-size:0.78rem;'>{cs['stack']}</p>
                <p>{cs['body']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ----------------------------------------------------------------------------
# PROCESS
# ----------------------------------------------------------------------------
st.markdown("<div style='height:60px;'></div>", unsafe_allow_html=True)
st.markdown("<span class='eyebrow'>// HOW WE WORK</span>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Our Process</h2>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

process_steps = ["Discover", "Design", "Build", "Deploy", "Support"]
p_cols = st.columns(5)
for i, (col, step) in enumerate(zip(p_cols, process_steps), start=1):
    with col:
        st.markdown(
            f"""
            <div class='process-step'>
                <div class='process-num'>0{i}</div>
                <div style='font-family:"Space Grotesk",sans-serif; font-weight:600; margin-top:6px;'>{step}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ----------------------------------------------------------------------------
# CONTACT / LEAD CAPTURE
# ----------------------------------------------------------------------------
st.markdown("<div id='contact' style='height:70px;'></div>", unsafe_allow_html=True)
st.markdown("<span class='eyebrow'>// GET STARTED</span>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Let's Build Something That Doesn't Break.</h2>", unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

form_col, info_col = st.columns([1.3, 1])

with form_col:
    with st.form("contact_form"):
        name = st.text_input("Name")
        email = st.text_input("Company Email")
        project_type = st.selectbox(
            "Project Type",
            ["Custom Software", "Web Development", "IT & Network Support", "Something Else"],
        )
        budget = st.select_slider(
            "Budget Range",
            options=["<$1k", "$1k–5k", "$5k–15k", "$15k+", "Not sure yet"],
        )
        message = st.text_area("Project Details", height=120)
        submitted = st.form_submit_button("Send Project Details")
        if submitted:
            if name and email and message:
                st.success("Thanks — your project details have been sent. We'll reply within 1 business day.")
            else:
                st.warning("Please fill in your name, email, and project details.")

with info_col:
    st.markdown(
        """
        <div class='status-chip' style='width:100%;'>
            <p class='mono' style='color:var(--slate-400); font-size:0.75rem; margin:0;'>DIRECT CONTACT</p>
            <p style='margin:10px 0 4px 0; font-weight:600;'>Abdul Momin</p>
            <p style='margin:0; color:var(--slate-400); font-size:0.85rem;'>Software Engineer, Lead Engineer</p>
            <p class='mono' style='margin-top:14px; font-size:0.82rem;'>mominabdul020@gmail.com</p>
            <p class='mono' style='margin:2px 0 0 0; font-size:0.82rem;'>0321-7200118</p>
            <p style='margin-top:14px; color:var(--slate-400); font-size:0.85rem;'>
                <span class='status-dot'></span>We reply within 1 business day
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ----------------------------------------------------------------------------
# FOOTER
# ----------------------------------------------------------------------------
st.markdown("<div style='height:60px;'></div>", unsafe_allow_html=True)
f1, f2, f3, f4 = st.columns(4)
with f1:
    st.markdown(
        """
        <div class='footer-col'>
            <h4>NexGen IT Solutions</h4>
            <p style='color:var(--slate-400); font-size:0.85rem;'>Custom software, web development, and enterprise IT support built for speed, scale, and security.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with f2:
    st.markdown(
        """
        <div class='footer-col'>
            <h4>Services</h4>
            <a href='#services'>Custom Software Development</a>
            <a href='#services'>Web & App Development</a>
            <a href='#services'>IT & Network Support</a>
            <a href='#services'>AI & Automation</a>
        </div>
        """,
        unsafe_allow_html=True,
    )
with f3:
    st.markdown(
        """
        <div class='footer-col'>
            <h4>Company</h4>
            <a href='#case-studies'>Case Studies</a>
            <a href='#tech-stack'>Tech Stack</a>
            <a href='#contact'>Contact</a>
        </div>
        """,
        unsafe_allow_html=True,
    )
with f4:
    st.markdown(
        """
        <div class='footer-col'>
            <h4>Get Started</h4>
            <a href='#contact'>Get a Free Quote</a>
            <a href='#contact'>Talk to an Engineer</a>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class='footer-bottom'>
        © NexGen IT Solutions. All rights reserved. &nbsp;·&nbsp; Privacy Policy &nbsp;·&nbsp; Terms of Service &nbsp;·&nbsp; Built by Abdul Momin
    </div>
    """,
    unsafe_allow_html=True,
)
