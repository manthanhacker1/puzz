import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="For Manisha 🌻",
    page_icon="🌻",
    layout="centered"
)

html_code = r"""
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Poppins:wght@300;400;500;600&display=swap');

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    padding: 0;
    background: linear-gradient(145deg, #fff9e9, #fff0cf, #fff8e9);
    font-family: 'Poppins', sans-serif;
    color: #60431d;
    overflow-x: hidden;
}

.container {
    max-width: 700px;
    margin: auto;
    padding: 35px 18px 50px;
    text-align: center;
}

h1 {
    font-family: 'Playfair Display', serif;
    font-size: clamp(32px, 7vw, 48px);
    color: #9b641b;
    margin-bottom: 8px;
}

.subtitle {
    font-size: 14px;
    color: #9b8058;
    margin-bottom: 30px;
}

.garden {
    height: 310px;
    position: relative;
    display: flex;
    align-items: flex-end;
    justify-content: center;
    gap: 10px;
    padding-bottom: 20px;
    overflow: hidden;
    border-radius: 24px;
    background: linear-gradient(to bottom, #dff3ff 0%, #f8f5dc 75%, #b9d88d 100%);
    box-shadow: 0 12px 35px rgba(120, 94, 40, 0.12);
}

.sunflower {
    position: relative;
    width: 90px;
    height: 235px;
    transform-origin: bottom center;
    animation: sway 3s ease-in-out infinite;
}

.sunflower:nth-child(2) {
    animation-delay: .4s;
    transform: scale(.85);
}

.sunflower:nth-child(3) {
    animation-delay: .8s;
    transform: scale(1.12);
}

.sunflower:nth-child(4) {
    animation-delay: .2s;
    transform: scale(.9);
}

.sunflower:nth-child(5) {
    animation-delay: .6s;
    transform: scale(.78);
}

@keyframes sway {
    0%, 100% { rotate: -2deg; }
    50% { rotate: 2deg; }
}

.stem {
    position: absolute;
    width: 7px;
    height: 155px;
    background: linear-gradient(to right, #47843c, #75a94a);
    left: 42px;
    bottom: 0;
    border-radius: 10px;
}

.leaf {
    position: absolute;
    width: 35px;
    height: 17px;
    background: #65a34e;
    border-radius: 100% 0 100% 0;
}

.leaf.left {
    left: 12px;
    bottom: 65px;
    transform: rotate(15deg);
}

.leaf.right {
    right: 5px;
    bottom: 105px;
    transform: rotate(195deg);
}

.head {
    position: absolute;
    width: 72px;
    height: 72px;
    top: 5px;
    left: 9px;
    z-index: 2;
    transform: scale(.65);
    transition: transform 1s ease;
}

.petals {
    position: absolute;
    inset: 0;
    opacity: 0;
    transform: scale(.1);
    transition: all 1.3s cubic-bezier(.2, 1.5, .4, 1);
}

.petal {
    position: absolute;
    width: 19px;
    height: 31px;
    left: 26px;
    top: 0;
    border-radius: 50%;
    background: linear-gradient(to bottom, #ffdf43, #f4a900);
    transform-origin: 9px 36px;
}

.center {
    position: absolute;
    width: 31px;
    height: 31px;
    background: radial-gradient(circle, #8b4b17, #4d2810);
    border: 3px solid #b97822;
    border-radius: 50%;
    top: 20px;
    left: 20px;
    z-index: 3;
}

.bud {
    position: absolute;
    width: 29px;
    height: 35px;
    background: #4c853c;
    border-radius: 50% 50% 45% 45%;
    top: 19px;
    left: 22px;
    transition: opacity .5s ease;
    z-index: 4;
}

.bloom .head {
    transform: scale(1);
}

.bloom .petals {
    opacity: 1;
    transform: scale(1);
}

.bloom .bud {
    opacity: 0;
}

.ground {
    position: absolute;
    bottom: 0;
    height: 23px;
    width: 100%;
    background: linear-gradient(#8cb85c, #6d9d46);
}

.card {
    margin: 25px auto 0;
    padding: 25px 20px;
    max-width: 520px;
    background: rgba(255,255,255,.75);
    border: 1px solid rgba(218, 174, 88, .3);
    border-radius: 22px;
    box-shadow: 0 8px 25px rgba(130, 95, 30, .07);
}

.message {
    font-family: 'Playfair Display', serif;
    font-size: 23px;
    color: #94621f;
    margin-bottom: 10px;
}

.description {
    font-size: 13px;
    line-height: 1.8;
    color: #8b7555;
}

button {
    border: none;
    border-radius: 50px;
    padding: 14px 28px;
    margin-top: 18px;
    background: linear-gradient(135deg, #f6bd38, #e99817);
    color: white;
    font-family: 'Poppins', sans-serif;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 1px;
    cursor: pointer;
    box-shadow: 0 7px 18px rgba(218, 151, 26, .25);
    transition: transform .2s, box-shadow .2s;
}

button:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 22px rgba(218, 151, 26, .35);
}

button:active {
    transform: scale(.96);
}

.hidden {
    display: none;
}

.reveal {
    animation: fadeUp 1.2s ease forwards;
}

@keyframes fadeUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

.drop {
    position: absolute;
    top: -25px;
    font-size: 23px;
    animation: rain 1.1s linear forwards;
    z-index: 10;
}

@keyframes rain {
    to {
        transform: translateY(350px);
        opacity: 0;
    }
}

.apology {
    text-align: left;
    line-height: 2;
    font-size: 14px;
    color: #765b37;
    margin-top: 15px;
}

.apology strong {
    color: #a36b1e;
}

.signature {
    font-family: 'Playfair Display', serif;
    font-size: 22px;
    color: #b17b25;
    margin-top: 22px;
}

.heart {
    color: #e77a76;
}

.footer {
    font-size: 12px;
    color: #b39b75;
    margin-top: 25px;
}

@media(max-width: 500px) {
    .garden {
        height: 270px;
        gap: 0;
    }
    .sunflower {
        transform: scale(.75);
        margin: -7px;
    }
    .sunflower:nth-child(3) {
        transform: scale(.9);
    }
    .card {
        padding: 22px 16px;
    }
}
</style>
</head>

<body>

<div class="container">

    <h1>For You, Manisha 🌻</h1>
    <div class="subtitle">A tiny little garden made with a little love...</div>

    <div class="garden" id="garden">

        <div class="sunflower">
            <div class="stem"></div>
            <div class="leaf left"></div>
            <div class="leaf right"></div>
            <div class="head">
                <div class="petals"></div>
                <div class="center"></div>
                <div class="bud"></div>
            </div>
        </div>

        <div class="sunflower">
            <div class="stem"></div>
            <div class="leaf left"></div>
            <div class="leaf right"></div>
            <div class="head">
                <div class="petals"></div>
                <div class="center"></div>
                <div class="bud"></div>
            </div>
        </div>

        <div class="sunflower">
            <div class="stem"></div>
            <div class="leaf left"></div>
            <div class="leaf right"></div>
            <div class="head">
                <div class="petals"></div>
                <div class="center"></div>
                <div class="bud"></div>
            </div>
        </div>

        <div class="sunflower">
            <div class="stem"></div>
            <div class="leaf left"></div>
            <div class="leaf right"></div>
            <div class="head">
                <div class="petals"></div>
                <div class="center"></div>
                <div class="bud"></div>
            </div>
        </div>

        <div class="sunflower">
            <div class="stem"></div>
            <div class="leaf left"></div>
            <div class="leaf right"></div>
            <div class="head">
                <div class="petals"></div>
                <div class="center"></div>
                <div class="bud"></div>
            </div>
        </div>

        <div class="ground"></div>
    </div>

    <div class="card" id="step1">
        <div class="message">Oh no! My flowers are thirsty... 💧</div>
        <div class="description">
            Manisha, this little garden needs your help.<br>
            Will you water these flowers?
        </div>
        <button onclick="waterFlowers()">💧 WATER THE FLOWERS</button>
    </div>

    <div class="card hidden" id="step2">
        <div class="message">Look! They're feeling better! 🌱</div>
        <div class="description">
            But something is still missing...<br>
            These flowers are waiting for one special thing.
            <br><br>
            Now give me your prettiest smile, Manisha!
        </div>
        <button onclick="bloomFlowers()">😊 HERE'S MY SMILE</button>
    </div>

    <div class="card hidden" id="step3">
        <div class="message">
            Dekha Manisha... 🌻
            <br>
            Tumhari smile ne khila diye ye flowers!
            <span class="heart">❤️</span>
        </div>

        <div class="description">
            But there's something more I wanted to tell you...
        </div>

        <div class="apology">
            Manisha, ek baat dil se kehni thi...

            <br><br>

            I'm genuinely sorry agar meri kisi baat ya action se
            tumhe hurt hua. Mera intention kabhi tumhe pareshan
            karna nahi tha, but I understand ki intention se zyada
            important hota hai ki saamne wale ko kaisa feel hua.

            <br><br>

            Kaash main us moment ko change kar pata.
            I can't undo it, but I can honestly say that
            <strong>I'm truly sorry.</strong>

            <br><br>

            Bas ek request hai... apni smile kabhi mat khona.
            Tumhari smile bahut special hai. ❤️
        </div>

        <div class="signature">
            Keep smiling, sunshine. 🌻
        </div>

        <div class="description" style="margin-top:12px;">
            Made with a little sunshine, just for you.
        </div>
    </div>

    <div class="footer">A little garden. A little apology. A lot of sunshine. ☀️</div>

</div>

<script>

// Create sunflower petals
document.querySelectorAll('.petals').forEach(function(group) {
    for (let i = 0; i < 12; i++) {
        const petal = document.createElement('div');
        petal.className = 'petal';
        petal.style.transform = `rotate(${i * 30}deg)`;
        group.appendChild(petal);
    }
});

// Water animation
function waterFlowers() {

    const garden = document.getElementById('garden');

    for (let i = 0; i < 18; i++) {
        const drop = document.createElement('div');
        drop.className = 'drop';
        drop.innerHTML = '💧';
        drop.style.left = Math.random() * 95 + '%';
        drop.style.animationDelay = Math.random() * 0.8 + 's';

        garden.appendChild(drop);

        setTimeout(() => drop.remove(), 2200);
    }

    document.getElementById('step1').classList.add('hidden');

    setTimeout(() => {
        const step2 = document.getElementById('step2');
        step2.classList.remove('hidden');
        step2.classList.add('reveal');
    }, 1000);
}

// Smile button triggers the flower bloom
function bloomFlowers() {

    document.querySelectorAll('.sunflower').forEach((flower, index) => {
        setTimeout(() => {
            flower.classList.add('bloom');
        }, index * 350);
    });

    document.getElementById('step2').classList.add('hidden');

    setTimeout(() => {
        const step3 = document.getElementById('step3');
        step3.classList.remove('hidden');
        step3.classList.add('reveal');

        step3.scrollIntoView({
            behavior: 'smooth',
            block: 'center'
        });
    }, 1900);
}

</script>

</body>
</html>
"""

components.html(html_code, height=900, scrolling=True)
