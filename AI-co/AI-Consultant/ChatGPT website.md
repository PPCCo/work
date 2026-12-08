All your suggestions are great. can you build me a single page professional and elegant looking website to begin with?

---

Absolutely. I would build this as a **premium, modern AI consultancy website**, positioning you as a senior AI transformation and engineering productivity expert rather than a freelance developer or generic AI agency.

For the first version, I recommend a single-page website with a clean, elegant design, strong messaging, and a clear path for prospective clients to engage you.

I'll use your existing technical direction of **SvelteKit 5**, with self-contained CSS and no unnecessary UI dependencies.

## **Website design direction**

**Visual identity**

Recommended

# **Intelligent. Precise. Professional.**

A premium technology consultancy aesthetic, combining enterprise credibility with modern AI innovation.

Midnight navy

Deep blue

Electric lime

Off-white

Slate

**Design characteristics**

- Sophisticated dark hero section.
- Generous whitespace and elegant typography.
- Subtle gradients and technical visual elements.
- Minimal animation and refined hover effects.
- Strong service cards and clear calls to action.
- Fully responsive desktop, tablet and mobile layouts.

The website will use your personal professional brand initially, with a business name that can be introduced later without redesigning everything.

## **First version — Single-page consulting website**

The page will contain:

1. **Hero:** Clear positioning and strong value proposition.
2. **Credibility:** 30 years engineering experience and agentic AI expertise.
3. **Services:** Three core consulting offerings.
4. **AI Software Factory:** Your signature technical capability.
5. **Business transformation:** IT and non-IT automation examples.
6. **Why work with me:** Your differentiators.
7. **Engagement process:** Discover → Design → Implement → Enable → Optimise.
8. **About:** Your professional background.
9. **Contact:** Consultation enquiry and email contact.

### **SvelteKit implementation**

Create the following file:

`src/routes/+page.svelte`

```

<script>
  let menuOpen = $state(false);

  const services = [
    {
      number: "01",
      icon: "⌘",
      title: "AI-Powered Software Engineering",
      description:
        "Transform traditional software development into intelligent, AI-powered engineering workflows.",
      items: [
        "AI Software Factory implementation",
        "Agentic full-stack development",
        "Automated testing and quality engineering",
        "Architecture and code optimisation",
        "AI engineering cost optimisation"
      ]
    },
    {
      number: "02",
      icon: "↗",
      title: "AI Transformation & Automation",
      description:
        "Identify opportunities to eliminate repetitive work, streamline operations and improve organisational productivity.",
      items: [
        "AI strategy and opportunity assessment",
        "Business process automation",
        "Intelligent document processing",
        "Workflow and operational automation",
        "Enterprise knowledge assistants"
      ]
    },
    {
      number: "03",
      icon: "✳",
      title: "AI Training & Enablement",
      description:
        "Equip your workforce with the knowledge and practical skills to use AI effectively in their everyday work.",
      items: [
        "AI training for software developers",
        "Agentic AI and advanced coding workflows",
        "AI productivity for business teams",
        "Executive AI advisory",
        "Organisation-wide AI adoption"
      ]
    }
  ];

  const advantages = [
    {
      number: "30+",
      title: "Years of engineering experience",
      description: "Deep understanding of enterprise software, architecture, engineering and quality."
    },
    {
      number: "2.5+",
      title: "Years of practical AI experience",
      description: "Hands-on experience building AI-powered software development systems."
    },
    {
      number: "End-to-end",
      title: "Practical implementation",
      description: "From identifying opportunities and designing solutions to implementation and adoption."
    },
    {
      number: "Outcome-led",
      title: "Business-focused results",
      description: "Focus on measurable improvements in productivity, quality, delivery and operating costs."
    }
  ];

  const process = [
    ["01", "Discover", "Understand your business, challenges and opportunities."],
    ["02", "Assess", "Identify where AI can deliver meaningful improvements."],
    ["03", "Design", "Develop a practical solution and implementation roadmap."],
    ["04", "Implement", "Build, integrate and deploy intelligent solutions."],
    ["05", "Enable", "Equip your people with the knowledge to use AI effectively."],
    ["06", "Optimise", "Measure results and continuously improve performance."]
  ];
</script>

<svelte:head>
  <title>Qaiser Abbas | AI Transformation & Engineering Productivity</title>
  <meta
    name="description"
    content="AI transformation, agentic software engineering, business automation and AI workforce enablement. Helping organisations achieve more with AI."
  />
  <meta name="theme-color" content="#101b2c" />
</svelte:head>

<div class="site-shell">
  <!-- Navigation -->
  <header class="navbar">
    <a class="brand" href="#home">
      <span class="brand-mark">Q<span>.</span></span>
      <span class="brand-name">QAISER ABBAS<small>AI TRANSFORMATION & ENGINEERING</small></span>
    </a>

    <button
      class="menu-toggle"
      onclick={() => menuOpen = !menuOpen}
      aria-label="Toggle navigation"
      aria-expanded={menuOpen}
    >
      {menuOpen ? "✕" : "☰"}
    </button>

    <nav class:open={menuOpen}>
      <a href="#services" onclick={() => menuOpen = false}>Services</a>
      <a href="#approach" onclick={() => menuOpen = false}>Our Approach</a>
      <a href="#about" onclick={() => menuOpen = false}>About</a>
      <a href="#contact" class="nav-cta" onclick={() => menuOpen = false}>
        Let's Talk <span>↗</span>
      </a>
    </nav>
  </header>

  <!-- Hero -->
  <section class="hero" id="home">
    <div class="hero-glow"></div>
    <div class="hero-grid"></div>

    <div class="hero-content">
      <div class="eyebrow"><span class="live-dot"></span> INDEPENDENT AI CONSULTANT · AUSTRALIA & GLOBAL</div>

      <h1>
        Make AI work<br />
        <span>for your business.</span>
      </h1>

      <p class="hero-subtitle">
        Transform the way you build software, operate your business
        and empower your people through intelligent AI solutions.
      </p>

      <p class="hero-detail">
        30 years of software engineering expertise. Practical agentic AI.
        A relentless focus on measurable business outcomes.
      </p>

      <div class="hero-actions">
        <a href="#contact" class="btn-primary">Let's discuss your goals <span>↗</span></a>
        <a href="#services" class="btn-secondary">Explore services <span>↓</span></a>
      </div>

      <div class="hero-proof">
        <div><strong>30+</strong><span>Years in technology</span></div>
        <div><strong>AI-First</strong><span>Engineering approach</span></div>
        <div><strong>Global</strong><span>Remote consulting</span></div>
      </div>
    </div>

    <div class="hero-visual">
      <div class="visual-orbit orbit-one"></div>
      <div class="visual-orbit orbit-two"></div>
      <div class="visual-core">
        <span>AI</span>
        <small>INTELLIGENCE<br />IN ACTION</small>
      </div>
      <div class="visual-node node-one">⌘ <span>AGENTIC AI</span></div>
      <div class="visual-node node-two">⚙ <span>AUTOMATION</span></div>
      <div class="visual-node node-three">✳ <span>ENGINEERING</span></div>
      <div class="visual-node node-four">↗ <span>PRODUCTIVITY</span></div>
    </div>

    <div class="hero-bottom">
      <span>ENGINEERING EXPERIENCE MEETS INTELLIGENT AUTOMATION</span>
      <span>SCROLL TO EXPLORE ↓</span>
    </div>
  </section>

  <!-- Intro -->
  <section class="intro section-padding">
    <div class="section-label">01 / THE OPPORTUNITY</div>
    <div class="intro-content">
      <h2>
        AI is not just another tool.<br />
        <span>It's a better way of working.</span>
      </h2>
      <p>
        The organisations that gain the most from AI will be those that
        go beyond experimenting with tools and fundamentally rethink
        how their people, processes and technology work together.
      </p>
      <p>
        I help organisations turn AI capabilities into practical,
        sustainable improvements — from autonomous software engineering
        to business process automation and workforce productivity.
      </p>
    </div>
  </section>

  <!-- Services -->
  <section class="services section-padding" id="services">
    <div class="section-label">02 / WHAT I DO</div>

    <div class="section-heading">
      <h2>Practical AI solutions.<br /><span>Meaningful business impact.</span></h2>
      <p>Three complementary areas of expertise. One objective: helping your organisation achieve more with AI.</p>
    </div>

    <div class="service-grid">
      {#each services as service}
        <article class="service-card">
          <div class="service-top">
            <span class="service-number">{service.number}</span>
            <span class="service-icon">{service.icon}</span>
          </div>
          <h3>{service.title}</h3>
          <p>{service.description}</p>
          <div class="service-divider"></div>
          <ul>
            {#each service.items as item}
              <li><span>↗</span>{item}</li>
            {/each}
          </ul>
          <a href="#contact" class="text-link">Discuss this service <span>→</span></a>
        </article>
      {/each}
    </div>
  </section>

  <!-- Software factory -->
  <section class="factory section-padding">
    <div class="factory-copy">
      <div class="section-label">03 / SIGNATURE CAPABILITY</div>
      <div class="factory-tag">AGENTIC ENGINEERING</div>
      <h2>Introducing the<br /><span>AI Software Factory.</span></h2>
      <p>
        Imagine a software engineering environment where specialised AI
        agents collaborate across the entire development lifecycle —
        from requirements and architecture to implementation, testing
        and documentation.
      </p>
      <p>
        I design and implement reusable agentic engineering frameworks
        that bring together AI agents, workflows, skills, commands,
        hooks, scripts and engineering standards.
      </p>
      <a href="#contact" class="btn-primary">Explore the possibilities <span>↗</span></a>
    </div>

    <div class="factory-panel">
      <div class="terminal-top">
        <div class="terminal-dots"><i></i><i></i><i></i></div>
        <span>AI SOFTWARE FACTORY / WORKFLOW</span>
        <span class="terminal-status">● ACTIVE</span>
      </div>
      <div class="terminal-body">
        <div class="terminal-heading">Development lifecycle</div>
        <div class="terminal-step">
          <span class="terminal-icon">01</span>
          <div><strong>Requirements Agent</strong><small>Analyse requirements and acceptance criteria</small></div>
          <span class="terminal-check">✓</span>
        </div>
        <div class="terminal-connector"></div>
        <div class="terminal-step">
          <span class="terminal-icon">02</span>
          <div><strong>Architecture Agent</strong><small>Design solution and technical approach</small></div>
          <span class="terminal-check">✓</span>
        </div>
        <div class="terminal-connector"></div>
        <div class="terminal-step active-step">
          <span class="terminal-icon">03</span>
          <div><strong>Development Agents</strong><small>Implement full-stack application features</small></div>
          <span class="terminal-processing">●</span>
        </div>
        <div class="terminal-connector"></div>
        <div class="terminal-step">
          <span class="terminal-icon">04</span>
          <div><strong>Quality Engineering</strong><small>Automated tests, reviews and validation</small></div>
          <span class="terminal-check">✓</span>
        </div>
        <div class="terminal-connector"></div>
        <div class="terminal-step">
          <span class="terminal-icon">05</span>
          <div><strong>Delivery & Documentation</strong><small>Verified deliverables and documentation</small></div>
          <span class="terminal-check">✓</span>
        </div>
        <div class="terminal-footer">
          <span>INTELLIGENT WORKFLOWS</span>
          <span>QUALITY BY DESIGN</span>
        </div>
      </div>
    </div>
  </section>

  <!-- Value -->
  <section class="value section-padding">
    <div class="section-label">04 / WHY WORK WITH ME</div>
    <div class="section-heading">
      <h2>Experience that goes<br /><span>beyond the technology.</span></h2>
      <p>AI delivers its greatest value when combined with deep technical knowledge and real-world business understanding.</p>
    </div>
    <div class="advantage-grid">
      {#each advantages as advantage}
        <article class="advantage">
          <strong>{advantage.number}</strong>
          <h3>{advantage.title}</h3>
          <p>{advantage.description}</p>
        </article>
      {/each}
    </div>
  </section>

  <!-- Approach -->
  <section class="approach section-padding" id="approach">
    <div class="section-label">05 / HOW WE WORK</div>
    <div class="section-heading">
      <h2>From opportunity<br /><span>to measurable outcomes.</span></h2>
      <p>A practical, structured approach to making AI work in your organisation.</p>
    </div>
    <div class="process-grid">
      {#each process as step}
        <article class="process-item">
          <span>{step[0]}</span>
          <h3>{step[1]}</h3>
          <p>{step[2]}</p>
        </article>
      {/each}
    </div>
  </section>

  <!-- About -->
  <section class="about section-padding" id="about">
    <div class="section-label">06 / ABOUT</div>
    <div class="about-grid">
      <div>
        <div class="about-accent">ENGINEERING DEPTH. AI VISION. PRACTICAL EXECUTION.</div>
        <h2>Technology experience.<br /><span>Forward-thinking execution.</span></h2>
      </div>
      <div class="about-copy">
        <p>
          I am an independent technology and AI consultant with over
          three decades of experience building full-stack applications,
          enterprise systems, APIs, databases and test automation solutions.
        </p>
        <p>
          Over recent years, I have focused on applying AI to software
          engineering, working with modern AI models and development tools
          to create agentic frameworks that automate and enhance the
          software development lifecycle.
        </p>
        <p>
          My approach combines established engineering discipline with
          the possibilities of modern AI — helping organisations adopt
          intelligent solutions without compromising quality, security
          or maintainability.
        </p>
        <a href="#contact" class="text-link">Let's explore what AI can do for your organisation →</a>
      </div>
    </div>
  </section>

  <!-- Contact -->
  <section class="contact section-padding" id="contact">
    <div class="contact-glow"></div>
    <div class="section-label">07 / LET'S CONNECT</div>
    <div class="contact-content">
      <div class="contact-tag">YOUR NEXT STEP STARTS HERE</div>
      <h2>Let's make AI<br /><span>work for you.</span></h2>
      <p>
        Whether you're looking to accelerate software delivery,
        automate business operations or enable your workforce with AI,
        let's discuss what is possible.
      </p>
      <a href="mailto:YOUR_EMAIL@example.com?subject=AI%20Consulting%20Enquiry" class="btn-primary contact-button">
        Start a conversation <span>↗</span>
      </a>
      <small>No obligation. Just a conversation about your goals and opportunities.</small>
    </div>
  </section>

  <!-- Footer -->
  <footer class="footer">
    <a href="#home" class="brand">
      <span class="brand-mark">Q<span>.</span></span>
      <span class="brand-name">QAISER ABBAS<small>AI TRANSFORMATION & ENGINEERING</small></span>
    </a>
    <span>© {new Date().getFullYear()} Qaiser Abbas. All rights reserved.</span>
    <a href="#home" class="back-top">BACK TO TOP ↑</a>
  </footer>
</div>

<style>
  @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');

  :global(*) { box-sizing: border-box; }
  :global(html) { scroll-behavior: smooth; scroll-padding-top: 90px; }
  :global(body) {
    margin: 0;
    background: #f5f7fa;
    color: #17263a;
    font-family: 'DM Sans', sans-serif;
  }
  :global(a) { text-decoration: none; color: inherit; }
  :global(button) { font: inherit; }
  .site-shell { width: 100%; overflow: hidden; }
  .section-padding { padding: 110px max(calc((100% - 1160px)/2), 7%); }
  .navbar {
    height: 82px; padding: 0 7%;
    display: flex; justify-content: space-between; align-items: center;
    background: #101b2c; color: white; position: relative; z-index: 10;
    border-bottom: 1px solid #ffffff13;
  }
  .brand { display: flex; align-items: center; gap: 12px; }
  .brand-mark {
    font: 800 34px 'Manrope', sans-serif; color: white;
    letter-spacing: -3px;
  }
  .brand-mark span { color: #c6f36a; }
  .brand-name { font: 800 12px 'Manrope', sans-serif; letter-spacing: 1.6px; }
  .brand-name small {
    display: block; font-size: 8px; color: #9caabe;
    letter-spacing: 1.4px; margin-top: 4px;
  }
  nav { display: flex; align-items: center; gap: 36px; font-size: 12px; color: #d2d9e3; }
  nav a:hover { color: #c6f36a; }
  .nav-cta { border: 1px solid #c6f36a; padding: 12px 19px; border-radius: 4px; color: #c6f36a; }
  .nav-cta span { margin-left: 10px; }
  .menu-toggle { display: none; }
  .hero {
    background: #101b2c; color: white; min-height: 700px;
    position: relative; padding: 115px 9% 85px;
    display: flex; align-items: center;
  }
  .hero-grid {
    position: absolute; inset: 0; opacity: .12;
    background-image: linear-gradient(#8da1b6 1px, transparent 1px),linear-gradient(90deg,#8da1b6 1px,transparent 1px);
    background-size: 65px 65px;
    mask-image: linear-gradient(90deg,transparent,black);
  }
  .hero-glow {
    position: absolute; width: 550px; height: 550px; right: 5%; top: 5%;
    background: radial-gradient(circle,#39536b60,transparent 70%);
  }
  .hero-content { max-width: 620px; position: relative; z-index: 2; }
  .eyebrow,.section-label,.factory-tag,.contact-tag {
    font-size: 10px; font-weight: 700; letter-spacing: 2px;
  }
  .eyebrow { color: #c6f36a; display: flex; align-items: center; gap: 11px; }
  .live-dot { width: 7px; height: 7px; border-radius: 50%; background: #c6f36a; box-shadow: 0 0 12px #c6f36a; }
  h1,h2,h3,p { margin-top: 0; }
  h1,h2 { font-family: 'Manrope',sans-serif; letter-spacing: -2px; }
  h1 { font-size: clamp(52px,6vw,78px); line-height: 1.1; margin: 30px 0 24px; }
  h1 span,.section-heading h2 span,.intro h2 span,.factory h2 span,.about h2 span,.contact h2 span { color: #c6f36a; }
  .hero-subtitle { font-size: 19px; line-height: 1.7; color: #e1e7ee; max-width: 570px; }
  .hero-detail { font-size: 13px; color: #9eacbd; line-height: 1.8; margin: 22px 0 32px; }
  .hero-actions { display: flex; gap: 24px; align-items: center; flex-wrap: wrap; }
  .btn-primary {
    display: inline-flex; gap: 20px; align-items: center; justify-content: center;
    background: #c6f36a; color: #142033; font-size: 12px; font-weight: 800;
    padding: 17px 23px; border-radius: 4px; transition: .2s;
  }
  .btn-primary:hover { background: white; transform: translateY(-2px); }
  .btn-secondary { color: #d5deea; font-size: 12px; }
  .btn-secondary span { margin-left: 10px; color: #c6f36a; }
  .hero-proof { display: flex; gap: 45px; margin-top: 72px; border-top: 1px solid #ffffff24; padding-top: 26px; }
  .hero-proof div { display: flex; flex-direction: column; gap: 5px; }
  .hero-proof strong { font: 800 19px 'Manrope'; color: #c6f36a; }
  .hero-proof span { font-size: 10px; color: #9eacbd; }
  .hero-visual {
    width: 420px; height: 420px; position: absolute; right: 9%; top: 50%;
    transform: translateY(-50%); display: grid; place-items: center;
  }
  .visual-orbit { position: absolute; border: 1px solid #c6f36a38; border-radius: 50%; }
  .orbit-one { width: 270px; height: 270px; }
  .orbit-two { width: 385px; height: 385px; border-style: dashed; }
  .visual-core {
    width: 155px; height: 155px; border-radius: 50%; display: flex;
    flex-direction: column; justify-content: center; align-items: center;
    background: linear-gradient(145deg,#263f56,#15263a);
    border: 1px solid #c6f36a75; box-shadow: 0 0 70px #c6f36a18;
  }
  .visual-core span { font: 800 58px 'Manrope'; color: #c6f36a; }
  .visual-core small { font-size: 8px; letter-spacing: 2px; text-align: center; color: #b3c0cf; }
  .visual-node {
    position: absolute; padding: 12px 15px; border: 1px solid #ffffff2c;
    background: #1c3047; border-radius: 5px; color: #c6f36a;
    box-shadow: 0 10px 30px #0003; font-size: 15px;
  }
  .visual-node span { font-size: 8px; letter-spacing: 1px; color: #d7e0e9; margin-left: 7px; }
  .node-one { top: 25px; left: 135px; }
  .node-two { right: -8px; top: 175px; }
  .node-three { bottom: 30px; left: 112px; }
  .node-four { left: -8px; top: 175px; }
  .hero-bottom {
    position: absolute; bottom: 24px; left: 9%; right: 9%;
    display: flex; justify-content: space-between; font-size: 8px;
    letter-spacing: 1.5px; color: #8190a2;
  }
  .intro { display: grid; grid-template-columns: .7fr 1.5fr; gap: 80px; background: white; }
  .section-label { color: #7890a6; padding-top: 9px; }
  .intro h2,.section-heading h2,.factory h2,.about h2,.contact h2 {
    font-size: clamp(35px,4vw,48px); line-height: 1.2; margin-bottom: 27px;
  }
  .intro h2 span,.section-heading h2 span,.about h2 span { color: #8295a7; }
  .intro p,.section-heading p { font-size: 14px; color: #6d7b8b; line-height: 1.9; max-width: 690px; }
  .services { background: #f5f7fa; }
  .section-heading { display: flex; justify-content: space-between; gap: 40px; align-items: end; margin: 35px 0 55px; }
  .section-heading h2 { margin-bottom: 0; }
  .section-heading p { max-width: 380px; margin-bottom: 5px; }
  .service-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 20px; }
  .service-card {
    background: white; border: 1px solid #e5eaf0; padding: 30px 25px;
    border-radius: 7px; display: flex; flex-direction: column; min-height: 440px;
    transition: .25s;
  }
  .service-card:hover { transform: translateY(-6px); border-color: #b3d76c; box-shadow: 0 20px 45px #1420330c; }
  .service-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 27px; }
  .service-number { font-size: 11px; color: #95a3b2; }
  .service-icon { font-size: 27px; color: #759443; }
  .service-card h3 { font: 700 20px 'Manrope'; line-height: 1.4; }
  .service-card>p { font-size: 12px; color: #748294; line-height: 1.8; min-height: 65px; }
  .service-divider { border-top: 1px solid #e8edf1; margin: 7px 0 20px; }
  .service-card ul { list-style: none; padding: 0; margin: 0 0 25px; }
  .service-card li { font-size: 11px; color: #556477; margin-bottom: 13px; display: flex; gap: 10px; }
  .service-card li span { color: #8da94f; }
  .text-link { font-size: 11px; font-weight: 800; color: #435a70; margin-top: auto; }
  .text-link span { color: #8cae4a; margin-left: 7px; }
  .factory { background: #101b2c; color: white; display: grid; grid-template-columns: 1fr 1fr; gap: 75px; align-items: center; }
  .factory .section-label { color: #9cabbc; }
  .factory-tag { color: #c6f36a; margin: 35px 0 17px; font-size: 9px; }
  .factory h2 { margin-bottom: 25px; }
  .factory-copy>p { font-size: 13px; line-height: 2; color: #aab8c7; }
  .factory-copy .btn-primary { margin-top: 20px; }
  .factory-panel { background: #17273b; border: 1px solid #34465a; border-radius: 7px; overflow: hidden; box-shadow: 0 25px 70px #0004; }
  .terminal-top { padding: 17px; border-bottom: 1px solid #ffffff15; display: flex; align-items: center; gap: 13px; font-size: 8px; letter-spacing: 1px; color: #9eacbd; }
  .terminal-dots { display: flex; gap: 5px; }
  .terminal-dots i { width: 7px; height: 7px; border-radius: 50%; background: #8295a7; }
  .terminal-dots i:first-child { background: #da847c; }
  .terminal-dots i:nth-child(2) { background: #e4c46b; }
  .terminal-dots i:nth-child(3) { background: #9fca75; }
  .terminal-status { margin-left: auto; color: #c6f36a; }
  .terminal-body { padding: 25px; }
  .terminal-heading { color: #e5ebf1; font: 700 13px 'Manrope'; margin-bottom: 22px; }
  .terminal-step { display: flex; align-items: center; gap: 13px; padding: 12px; border: 1px solid #ffffff12; border-radius: 4px; }
  .terminal-icon { font: 700 11px 'Manrope'; color: #c6f36a; }
  .terminal-step div { display: flex; flex-direction: column; gap: 5px; flex: 1; }
  .terminal-step strong { font-size: 10px; }
  .terminal-step small { font-size: 8px; color: #8c9bac; }
  .terminal-check { color: #c6f36a; }
  .terminal-processing { color: #e9bd6e; animation: pulse 1.5s infinite; }
  .active-step { border-color: #c6f36a6b; background: #c6f36a0a; }
  .terminal-connector { height: 14px; border-left: 1px dashed #8195a7; margin-left: 18px; }
  .terminal-footer { display: flex; justify-content: space-between; font-size: 8px; color: #8496a9; letter-spacing: 1px; margin-top: 25px; }
  @keyframes pulse { 50% { opacity: .25; } }
  .value { background: white; }
  .advantage-grid { display: grid; grid-template-columns: repeat(4,1fr); gap: 30px; }
  .advantage { border-top: 2px solid #c6d0d9; padding-top: 23px; }
  .advantage>strong { font: 800 30px 'Manrope'; color: #809b4d; }
  .advantage h3 { font: 700 15px 'Manrope'; margin: 17px 0 12px; }
  .advantage p,.process-item p { font-size: 11px; color: #788696; line-height: 1.9; }
  .approach { background: #f5f7fa; }
  .process-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 45px 30px; }
  .process-item { border-top: 1px solid #d5dee6; padding-top: 22px; }
  .process-item>span { font-size: 11px; color: #8ba64f; font-weight: 800; }
  .process-item h3 { font: 700 18px 'Manrope'; margin: 15px 0 10px; }
  .about { background: white; display: grid; grid-template-columns: .85fr 1.15fr; gap: 75px; }
  .about-accent { font-size: 9px; color: #81984f; letter-spacing: 1.5px; line-height: 2; margin: 35px 0 17px; }
  .about h2 { font-size: clamp(33px,3.5vw,43px); }
  .about h2 span { color: #8295a7; }
  .about-copy p { font-size: 13px; line-height: 2; color: #657487; margin-bottom: 20px; }
  .about-copy .text-link { display: inline-block; margin-top: 10px; }
  .contact { background: #101b2c; color: white; text-align: center; position: relative; }
  .contact-glow { position: absolute; width: 450px; height: 450px; border-radius: 50%; background: #3d5a3330; filter: blur(80px); top: 0; left: 50%; transform: translateX(-50%); }
  .contact .section-label { position: relative; }
  .contact-content { max-width: 650px; margin: 35px auto 0; position: relative; }
  .contact-tag { color: #c6f36a; margin-bottom: 22px; }
  .contact h2 { font-size: clamp(50px,6vw,68px); margin-bottom: 22px; }
  .contact-content>p { color: #aab7c7; font-size: 14px; line-height: 1.9; max-width: 550px; margin: 0 auto 32px; }
  .contact-button { padding: 18px 30px; }
  .contact-content>small { display: block; font-size: 10px; color: #8291a3; margin-top: 20px; }
  .footer { background: #0b1421; color: #8291a3; padding: 30px 7%; display: flex; justify-content: space-between; align-items: center; gap: 20px; }
  .footer .brand-mark { font-size: 27px; }
  .footer .brand-name { font-size: 10px; }
  .footer>span,.back-top { font-size: 9px; }
  .back-top { letter-spacing: 1px; color: #c6f36a; }

  @media(max-width:1000px) {
    .hero-visual { opacity: .23; right: -100px; }
    .hero-content { max-width: 680px; }
    .service-grid { grid-template-columns: 1fr 1fr; }
    .service-card:last-child { grid-column: span 2; }
    .factory { gap: 35px; }
    .advantage-grid { grid-template-columns: 1fr 1fr; }
  }
  @media(max-width:700px) {
    .navbar { height: 72px; padding: 0 6%; }
    .menu-toggle { display: block; background: none; color: white; border: 0; font-size: 24px; cursor: pointer; }
    nav { display: none; position: absolute; top: 72px; left: 0; right: 0; background: #101b2c; padding: 25px 7%; flex-direction: column; align-items: stretch; gap: 24px; border-top: 1px solid #ffffff18; }
    nav.open { display: flex; }
    .nav-cta { text-align: center; }
    .hero { min-height: 690px; padding: 85px 7% 90px; }
    .hero-visual { opacity: .11; right: -185px; transform: translateY(-50%) scale(.8); }
    .hero-bottom { left: 7%; right: 7%; font-size: 7px; }
    .hero-bottom span:first-child { max-width: 65%; }
    .hero-proof { gap: 23px; margin-top: 55px; }
    .hero-proof strong { font-size: 16px; }
    .hero-proof span { font-size: 8px; }
    .section-padding { padding: 75px 7%; }
    .intro,.about,.factory { grid-template-columns: 1fr; gap: 35px; }
    .intro { gap: 22px; }
    .section-heading { display: block; margin: 25px 0 35px; }
    .section-heading p { margin-top: 20px; }
    .service-grid { grid-template-columns: 1fr; }
    .service-card:last-child { grid-column: auto; }
    .service-card { min-height: auto; }
    .factory-panel { min-width: 0; }
    .terminal-body { padding: 17px; }
    .terminal-step { gap: 9px; padding: 10px 7px; }
    .terminal-step small { font-size: 7px; }
    .advantage-grid { grid-template-columns: 1fr 1fr; gap: 30px 20px; }
    .process-grid { grid-template-columns: 1fr 1fr; gap: 28px 20px; }
    .about { gap: 20px; }
    .footer { padding: 30px 7%; flex-wrap: wrap; }
    .footer>span { order: 3; width: 100%; }
  }
  @media(max-width:400px) {
    .hero-proof { gap: 14px; }
    .hero-proof span { max-width: 85px; }
    .advantage-grid,.process-grid { grid-template-columns: 1fr; }
  }
</style>

```

## **Before publishing: five things to customise**

1. **Email address:** Replace `YOUR_EMAIL@example.com` with your professional business email.
2. **Business name:** Decide whether to use your personal name or a separate consultancy brand.
3. **LinkedIn:** Add a link to your professional LinkedIn profile.
4. **Portfolio:** Once ready, link your Software Factory demonstrations and case studies.
5. **Domain:** Connect your chosen domain and deploy through Vercel.

## **My recommendations for the next iteration**

I would eventually add the following without making the landing page cluttered:

- A dedicated AI Software Factory demonstration section.
- Downloadable corporate capability statement (PDF).
- A consultation enquiry form.
- Client testimonials and measurable case studies.
- A dedicated section for international consulting engagements.
- A privacy policy and terms of service.

**One important branding decision before we refine this:** Do you want to market the consultancy under your own name, **Qaiser Abbas**, or establish a separate professional business brand (for example, a name that could eventually become a boutique AI consultancy with additional consultants)? This will influence the logo, website identity and long-term positioning.