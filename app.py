
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="A Little Something for Manisha",
    page_icon="🌹",
    layout="wide"
)

st.markdown("""
<style>
#MainMenu, header, footer {visibility:hidden;}
.block-container {padding:0!important;max-width:100%!important;}
iframe {border:0!important;}
</style>
""", unsafe_allow_html=True)

html = r"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&display=swap');

* { box-sizing: border-box; }

body {
    margin: 0;
    background: #fff8f6;
    color: #563d45;
}

.scene {
    min-height: 1000px;
    position: relative;
    overflow: hidden;
    text-align: center;
    padding: 55px 20px 70px;
    background:
      radial-gradient(ellipse at 50% 35%, #fff 0%, transparent 60%),
      linear-gradient(145deg, #fff7f5, #f9e8eb 55%, #f8e7df);
}

.scene:before {
    content: "";
    position: absolute;
    inset: 0;
    pointer-events: none;
    opacity: .5;
    background-image:
      radial-gradient(#d6a9ae 1px, transparent 1px);
    background-size: 35px 35px;
}

.content {
    max-width: 720px;
    margin: auto;
    position: relative;
    z-index: 2;
}

.small-title {
    font: 12px 'Cormorant Garamond', serif;
    letter-spacing: 5px;
    text-transform: uppercase;
    color: #ad7c85;
}

h1 {
    font: 400 clamp(43px, 8vw, 75px) 'Playfair Display', serif;
    line-height: 1.15;
    color: #754b59;
    margin: 20px 0 8px;
}

h1 em {
    color: #bd7589;
    font-weight: 400;
}

.subtitle {
    font: italic 19px 'Cormorant Garamond', serif;
    color: #a27b83;
    margin: 10px auto 0;
}

.bouquet {
    width: min(100%, 530px);
    height: 380px;
    margin: 10px auto 0;
    position: relative;
}

.bouquet svg {
    width: 100%;
    height: 100%;
    overflow: visible;
}

.stem {
    fill: none;
    stroke: #638b69;
    stroke-width: 5;
    stroke-linecap: round;
    stroke-dasharray: 300;
    stroke-dashoffset: 300;
    animation: grow 2.8s ease forwards;
}

.leaf {
    fill: #719777;
    transform-box: fill-box;
    transform-origin: center;
    animation: leaf 1.3s ease 1.6s both;
}

@keyframes grow {
    to { stroke-dashoffset: 0; }
}

@keyframes leaf {
    from { transform: scale(0); }
    to { transform: scale(1); }
}

.rose {
    transform-box: fill-box;
    transform-origin: center;
    animation: bloom 1.8s cubic-bezier(.2,.8,.2,1) both;
}

.rose.delay1 { animation-delay: .4s; }
.rose.delay2 { animation-delay: .8s; }
.rose.delay3 { animation-delay: 1.1s; }

@keyframes bloom {
    0% { transform: scale(.02) rotate(-30deg); opacity: 0; }
    70% { transform: scale(1.12) rotate(5deg); opacity: 1; }
    100% { transform: scale(1) rotate(0); opacity: 1; }
}

.petals {
    fill: #bd4568;
    stroke: #e98ca1;
    stroke-width: 1.4;
}

.inner {
    fill: #e77991;
    stroke: #f5a9b4;
    stroke-width: 1;
}

.core { fill: #862a49; }

.rose2 .petals { fill: #d76c83; }
.rose2 .inner { fill: #f3a2ae; }

.rose3 .petals { fill: #a93259; }
.rose3 .inner { fill: #dc6381; }

.ribbon {
    fill: #c18b8b;
    stroke: #f0c4c4;
    stroke-width: 1.5;
}

.note {
    max-width: 560px;
    margin: 5px auto 0;
    padding: 34px 30px;
    border: 1px solid #e9c7ca;
    border-radius: 5px;
    background: rgba(255,255,255,.63);
    box-shadow: 0 15px 55px #a66e7c12;
}

.note-label {
    font: 11px 'Cormorant Garamond', serif;
    letter-spacing: 4px;
    color: #b47e89;
    text-transform: uppercase;
}

.note h2 {
    font: italic 32px 'Playfair Display', serif;
    font-weight: 400;
    color: #a65d73;
    margin: 17px 0 20px;
}

.note p {
    font: 19px/1.8 'Cormorant Garamond', serif;
    color: #765b61;
    margin: 13px 0;
}

.signature {
    font: italic 23px 'Playfair Display', serif;
    color: #b16d81;
    margin-top: 25px;
}

.footer {
    font: italic 16px 'Cormorant Garamond', serif;
    color: #aa8188;
    margin-top: 30px;
}

.falling {
    position: absolute;
    z-index: 1;
    top: -35px;
    pointer-events: none;
    color: #d9849b;
    opacity: 0;
    animation: fall linear infinite;
}

@keyframes fall {
    0% { transform: translateY(-20px) rotate(0deg); opacity: 0; }
    15% { opacity: .7; }
    85% { opacity: .5; }
    100% { transform: translateY(1100px) rotate(300deg); opacity: 0; }
}

.glow {
    position: absolute;
    width: 170px;
    height: 170px;
    border-radius: 50%;
    background: #fff;
    filter: blur(65px);
    opacity: .65;
}

.glow.left { left: -90px; top: 300px; }
.glow.right { right: -90px; top: 500px; }

@media(max-width:500px) {
    .scene { padding: 42px 13px 55px; }
    .bouquet { height: 290px; }
    .note { padding: 27px 19px; }
    .note p { font-size: 18px; }
}
</style>
</head>

<body>
<div class="scene">
    <div class="glow left"></div>
    <div class="glow right"></div>

    <div class="content">
        <div class="small-title">A little something, made with love</div>

        <h1>For You,<br><em>Manisha</em></h1>

        <div class="subtitle">
            Because some people deserve flowers, even on ordinary days.
        </div>

        <div class="bouquet">
        <svg viewBox="0 0 530 380" role="img" aria-label="A bouquet of blooming pink and red roses">

            <!-- Stems -->
            <path class="stem" d="M265 345 Q250 220 115 100"/>
            <path class="stem" d="M265 345 Q260 205 205 65"/>
            <path class="stem" d="M265 345 Q265 190 270 45"/>
            <path class="stem" d="M265 345 Q290 205 365 70"/>
            <path class="stem" d="M265 345 Q310 230 425 130"/>
            <path class="stem" d="M265 345 Q210 230 165 165"/>

            <!-- Leaves -->
            <path class="leaf" d="M220 255 Q145 200 160 250 Q184 278 220 255Z"/>
            <path class="leaf" d="M288 245 Q365 185 345 240 Q320 270 288 245Z"/>
            <path class="leaf" d="M240 300 Q180 265 190 305 Q211 328 240 300Z"/>
            <path class="leaf" d="M290 305 Q350 260 338 304 Q320 328 290 305Z"/>
            <path class="leaf" d="M165 180 Q95 130 110 185 Q132 208 165 180Z"/>
            <path class="leaf" d="M365 170 Q425 120 415 175 Q395 198 365 170Z"/>

            <!-- Rose 1 -->
            <g class="rose rose2 delay1" transform="translate(112 93)">
                <ellipse class="petals" rx="34" ry="27" transform="rotate(-20)"/>
                <ellipse class="petals" rx="31" ry="25" transform="rotate(35)"/>
                <ellipse class="petals" rx="29" ry="31" transform="rotate(75)"/>
                <ellipse class="petals" rx="26" ry="32" transform="rotate(130)"/>
                <ellipse class="inner" rx="18" ry="20" transform="rotate(-25)"/>
                <path class="core" d="M-10 -4 Q-5 -19 9 -10 Q20 3 4 15 Q-11 15 -10 -4Z"/>
            </g>

            <!-- Rose 2 -->
            <g class="rose delay2" transform="translate(205 59)">
                <ellipse class="petals" rx="35" ry="28" transform="rotate(-20)"/>
                <ellipse class="petals" rx="32" ry="25" transform="rotate(35)"/>
                <ellipse class="petals" rx="29" ry="31" transform="rotate(75)"/>
                <ellipse class="petals" rx="27" ry="32" transform="rotate(130)"/>
                <ellipse class="inner" rx="19" ry="20" transform="rotate(-25)"/>
                <path class="core" d="M-10 -4 Q-5 -19 9 -10 Q20 3 4 15 Q-11 15 -10 -4Z"/>
            </g>

            <!-- Rose 3 -->
            <g class="rose rose3" transform="translate(270 39) scale(1.12)">
                <ellipse class="petals" rx="35" ry="28" transform="rotate(-20)"/>
                <ellipse class="petals" rx="32" ry="25" transform="rotate(35)"/>
                <ellipse class="petals" rx="29" ry="31" transform="rotate(75)"/>
                <ellipse class="petals" rx="27" ry="32" transform="rotate(130)"/>
                <ellipse class="inner" rx="19" ry="20" transform="rotate(-25)"/>
                <path class="core" d="M-10 -4 Q-5 -19 9 -10 Q20 3 4 15 Q-11 15 -10 -4Z"/>
            </g>

            <!-- Rose 4 -->
            <g class="rose rose2 delay3" transform="translate(365 67)">
                <ellipse class="petals" rx="34" ry="27" transform="rotate(-20)"/>
                <ellipse class="petals" rx="31" ry="25" transform="rotate(35)"/>
                <ellipse class="petals" rx="29" ry="31" transform="rotate(75)"/>
                <ellipse class="petals" rx="26" ry="32" transform="rotate(130)"/>
                <ellipse class="inner" rx="18" ry="20" transform="rotate(-25)"/>
                <path class="core" d="M-10 -4 Q-5 -19 9 -10 Q20 3 4 15 Q-11 15 -10 -4Z"/>
            </g>

            <!-- Rose 5 -->
            <g class="rose rose3 delay1" transform="translate(425 126) scale(.78)">
                <ellipse class="petals" rx="34" ry="27"/>
                <ellipse class="petals" rx="29" ry="31" transform="rotate(70)"/>
                <ellipse class="inner" rx="18" ry="20"/>
                <path class="core" d="M-10 -4 Q-5 -19 9 -10 Q20 3 4 15 Q-11 15 -10 -4Z"/>
            </g>

            <!-- Rose 6 -->
            <g class="rose delay3" transform="translate(165 159) scale(.75)">
                <ellipse class="petals" rx="34" ry="27"/>
                <ellipse class="petals" rx="29" ry="31" transform="rotate(70)"/>
                <ellipse class="inner" rx="18" ry="20"/>
                <path class="core" d="M-10 -4 Q-5 -19 9 -10 Q20 3 4 15 Q-11 15 -10 -4Z"/>
            </g>

            <!-- Bouquet wrapping -->
            <path d="M175 255 Q265 280 355 255 L320 360 Q265 380 210 360Z"
                  fill="#f0d8d4" opacity=".88"/>
            <path d="M175 255 Q265 280 355 255" fill="none" stroke="#d4a5a4" stroke-width="3"/>
            <path class="ribbon" d="M225 295 Q265 310 305 295 L293 326 Q265 316 237 326Z"/>
            <path class="ribbon" d="M240 312 Q200 332 205 360 Q242 345 260 315Z"/>
            <path class="ribbon" d="M290 312 Q330 332 325 360 Q288 345 270 315Z"/>

        </svg>
        </div>

        <div class="note">
            <div class="note-label">A little note from my heart</div>

            <h2>I'm truly sorry, Manisha.</h2>

            <p>
                I know things became difficult, and I feel genuinely bad
                that my actions played a part in it.
            </p>

            <p>
                I never wanted to be a reason for you to face any
                difficulty or uncomfortable situation. You didn't deserve that.
            </p>

            <p>
                I can't undo what happened, but I can learn from it
                and be more thoughtful with my actions.
            </p>

            <p>
                These flowers won't fix everything. I just wanted
                to do something small to make you smile and remind
                you how much I value you.
            </p>

            <div class="signature">
                With a sincere apology ❤️
            </div>
        </div>

        <div class="footer">
            Some flowers are given without a special occasion.
            Just because someone is special.
        </div>
    </div>
</div>

<script>
const scene = document.querySelector(".scene");

for(let i=0; i<22; i++){
    const petal = document.createElement("span");
    petal.className = "falling";
    petal.textContent = ["✿","❀","✧"][Math.floor(Math.random()*3)];
    petal.style.left = Math.random()*100 + "%";
    petal.style.animationDuration = (7 + Math.random()*9) + "s";
    petal.style.animationDelay = (Math.random()*10) + "s";
    petal.style.fontSize = (12 + Math.random()*13) + "px";
    scene.appendChild(petal);
}
</script>
</body>
</html>
"""

components.html(html, height=1250, scrolling=True)
