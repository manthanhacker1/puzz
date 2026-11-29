
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="A Little Sunshine for Manisha",
    page_icon="🌻",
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
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,500&family=Cormorant+Garamond:wght@400;500;600&display=swap');

*{box-sizing:border-box}
body{margin:0;background:#fff9e9;color:#65513b}
.scene{
 min-height:950px;position:relative;overflow:hidden;text-align:center;
 padding:48px 15px 65px;
 background:
 radial-gradient(ellipse at 50% 55%,#fffef1 0%,transparent 55%),
 linear-gradient(160deg,#fffaf0,#fff1d5 65%,#f7e6c7);
}
.content{max-width:720px;margin:auto;position:relative;z-index:2}
.kicker{font:12px 'Cormorant Garamond';letter-spacing:4px;text-transform:uppercase;color:#b58a4a}
h1{font:400 clamp(42px,8vw,70px) 'Playfair Display';color:#76552e;line-height:1.15;margin:20px 0 10px}
h1 em{color:#c28b35}
.subtitle{font:italic 20px 'Cormorant Garamond';color:#96794f;line-height:1.6}
.garden{
 height:350px;max-width:620px;margin:15px auto 5px;
 position:relative;
 background:linear-gradient(180deg,#fff9e9,#fff4d9);
 border-radius:50% 50% 18px 18px / 35% 35% 18px 18px;
}
.garden:after{
 content:"";position:absolute;bottom:0;left:0;right:0;height:65px;
 background:linear-gradient(0deg,#d9e4b6,#d9e4b600);
 border-radius:0 0 18px 18px;z-index:0;
}
.sunflower{position:absolute;bottom:30px;width:125px;height:300px;z-index:1}
.sunflower:nth-child(1){left:1%;transform:scale(.78)}
.sunflower:nth-child(2){left:18%;transform:scale(.95)}
.sunflower:nth-child(3){left:39%;transform:scale(1.12)}
.sunflower:nth-child(4){left:62%;transform:scale(.95)}
.sunflower:nth-child(5){left:80%;transform:scale(.78)}
.stem{fill:none;stroke:#668d4d;stroke-width:6;stroke-linecap:round}
.leaf{fill:#77a45c;stroke:#557c43;stroke-width:1}
.head{transform-origin:60px 70px;transform-box:view-box}
.petals{
 fill:#f3bd36;stroke:#df9d1c;stroke-width:1.5;
 transform-origin:60px 70px;transform-box:view-box;
 transform:scale(.08);opacity:0;
}
.petal2{fill:#ffd65b}
.center{
 fill:#59402b;stroke:#3e2d20;stroke-width:2;
 transform-origin:60px 70px;transform-box:view-box;
 transform:scale(.1);
}
.seed{fill:#c18b42;opacity:.8}
.bloom .petals{animation:openFlower 1.8s cubic-bezier(.2,.8,.2,1) forwards}
.bloom .petal2{animation-delay:.1s}
.bloom .center{animation:centerOpen 1.2s .55s forwards}
@keyframes openFlower{
 0%{transform:scale(.08);opacity:0}
 70%{transform:scale(1.13);opacity:1}
 100%{transform:scale(1);opacity:1}
}
@keyframes centerOpen{
 to{transform:scale(1)}
}
.closedbud{
 fill:#4f8247;stroke:#37633c;stroke-width:2;
 transform-origin:60px 70px;transform-box:view-box;
}
.bloom .closedbud{animation:budDisappear .7s forwards}
@keyframes budDisappear{to{transform:scale(.1);opacity:0}}
.flower-sway{animation:sway 4s ease-in-out infinite alternate;transform-origin:60px 260px}
@keyframes sway{from{rotate:-2deg}to{rotate:2deg}}
.note{
 max-width:530px;margin:12px auto 0;
 font:18px/1.7 'Cormorant Garamond';color:#806847;
 min-height:55px;padding:8px;
}
.action{
 border:0;border-radius:40px;padding:15px 28px;
 background:linear-gradient(120deg,#f3c85f,#df9d35);
 color:#563b1b;font-weight:600;font-size:14px;
 box-shadow:0 8px 25px #c18b3540;cursor:pointer;
 transition:.25s;margin:10px 5px;
}
.action:hover{transform:translateY(-3px);box-shadow:0 12px 30px #c18b3555}
.action:disabled{opacity:.5;cursor:default;transform:none}
#smileBtn{display:none;background:linear-gradient(120deg,#ffe3a0,#f3b94d)}
#final{display:none;animation:reveal 1.2s ease both}
@keyframes reveal{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:translateY(0)}}
.final-title{
 font:italic clamp(28px,6vw,43px) 'Playfair Display';
 color:#a66c25;line-height:1.35;margin:20px auto;
}
.final-note{
 max-width:530px;margin:18px auto;padding:22px;
 border:1px solid #e9d4a7;background:#ffffff85;border-radius:15px;
 font:18px/1.8 'Cormorant Garamond';color:#806847;
}
.drop{
 position:absolute;top:-25px;width:9px;height:15px;
 border-radius:60% 40% 60% 40%;background:#7fc8e8;
 opacity:0;z-index:4;pointer-events:none;
}
.watering .drop{animation:rain 1s ease-in infinite}
@keyframes rain{
 0%{transform:translateY(0) scale(.7);opacity:0}
 20%{opacity:.9}
 100%{transform:translateY(290px) scale(1);opacity:0}
}
.petal-fall{
 position:absolute;top:-30px;z-index:3;pointer-events:none;
 color:#efbd45;opacity:0;animation:fall 7s linear infinite;
}
@keyframes fall{
 0%{transform:translateY(-20px) rotate(0);opacity:0}
 15%{opacity:.8}
 100%{transform:translateY(1000px) rotate(360deg);opacity:0}
}
.footer{font:italic 16px 'Cormorant Garamond';color:#b08c5d;margin-top:35px}
@media(max-width:520px){
 .scene{padding:35px 8px 45px}
 .garden{height:280px}
 .sunflower{transform:scale(.7)!important}
 .sunflower:nth-child(1){left:-4%}
 .sunflower:nth-child(2){left:14%}
 .sunflower:nth-child(3){left:34%;transform:scale(.85)!important}
 .sunflower:nth-child(4){left:58%}
 .sunflower:nth-child(5){left:77%}
}
</style>
</head>
<body>
<div class="scene" id="scene">
 <div class="content">
  <div class="kicker">A little sunshine, just for you</div>
  <h1>Manisha's<br><em>Sunflower Garden</em></h1>
  <div class="subtitle">
   These little flowers are waiting for someone special.
  </div>

  <div class="garden" id="garden">

   <div class="sunflower"><svg viewBox="0 0 120 300">
    <g class="flower-sway">
     <path class="stem" d="M60 280 Q55 190 60 70"/>
     <path class="leaf" d="M57 205 Q8 165 13 205 Q32 233 57 205Z"/>
     <path class="leaf" d="M60 245 Q108 205 105 245 Q83 270 60 245Z"/>
     <g class="head">
      <g class="petals">
       <ellipse cx="60" cy="29" rx="12" ry="28"/>
       <ellipse cx="60" cy="111" rx="12" ry="28"/>
       <ellipse cx="19" cy="70" rx="28" ry="12"/>
       <ellipse cx="101" cy="70" rx="28" ry="12"/>
       <ellipse cx="31" cy="41" rx="12" ry="28" transform="rotate(-45 31 41)"/>
       <ellipse cx="89" cy="41" rx="12" ry="28" transform="rotate(45 89 41)"/>
       <ellipse cx="31" cy="99" rx="12" ry="28" transform="rotate(45 31 99)"/>
       <ellipse cx="89" cy="99" rx="12" ry="28" transform="rotate(-45 89 99)"/>
      </g>
      <circle class="center" cx="60" cy="70" r="26"/>
      <g class="closedbud"><ellipse cx="60" cy="70" rx="13" ry="25"/></g>
     </g>
    </g></svg></div>

   <div class="sunflower"><svg viewBox="0 0 120 300">
    <g class="flower-sway">
     <path class="stem" d="M60 280 Q70 180 60 70"/>
     <path class="leaf" d="M63 210 Q110 170 108 210 Q85 235 63 210Z"/>
     <path class="leaf" d="M59 245 Q12 207 15 245 Q38 267 59 245Z"/>
     <g class="head">
      <g class="petals petal2">
       <ellipse cx="60" cy="29" rx="12" ry="28"/>
       <ellipse cx="60" cy="111" rx="12" ry="28"/>
       <ellipse cx="19" cy="70" rx="28" ry="12"/>
       <ellipse cx="101" cy="70" rx="28" ry="12"/>
       <ellipse cx="31" cy="41" rx="12" ry="28" transform="rotate(-45 31 41)"/>
       <ellipse cx="89" cy="41" rx="12" ry="28" transform="rotate(45 89 41)"/>
       <ellipse cx="31" cy="99" rx="12" ry="28" transform="rotate(45 31 99)"/>
       <ellipse cx="89" cy="99" rx="12" ry="28" transform="rotate(-45 89 99)"/>
      </g>
      <circle class="center" cx="60" cy="70" r="26"/>
      <g class="closedbud"><ellipse cx="60" cy="70" rx="13" ry="25"/></g>
     </g>
    </g></svg></div>

   <div class="sunflower"><svg viewBox="0 0 120 300">
    <g class="flower-sway">
     <path class="stem" d="M60 280 Q45 180 60 70"/>
     <path class="leaf" d="M53 205 Q4 165 10 205 Q30 230 53 205Z"/>
     <path class="leaf" d="M60 245 Q108 205 105 245 Q83 270 60 245Z"/>
     <g class="head">
      <g class="petals">
       <ellipse cx="60" cy="29" rx="12" ry="28"/>
       <ellipse cx="60" cy="111" rx="12" ry="28"/>
       <ellipse cx="19" cy="70" rx="28" ry="12"/>
       <ellipse cx="101" cy="70" rx="28" ry="12"/>
       <ellipse cx="31" cy="41" rx="12" ry="28" transform="rotate(-45 31 41)"/>
       <ellipse cx="89" cy="41" rx="12" ry="28" transform="rotate(45 89 41)"/>
       <ellipse cx="31" cy="99" rx="12" ry="28" transform="rotate(45 31 99)"/>
       <ellipse cx="89" cy="99" rx="12" ry="28" transform="rotate(-45 89 99)"/>
      </g>
      <circle class="center" cx="60" cy="70" r="26"/>
      <g class="closedbud"><ellipse cx="60" cy="70" rx="13" ry="25"/></g>
     </g>
    </g></svg></div>

   <div class="sunflower"><svg viewBox="0 0 120 300">
    <g class="flower-sway">
     <path class="stem" d="M60 280 Q50 190 60 70"/>
     <path class="leaf" d="M57 210 Q8 170 13 210 Q32 235 57 210Z"/>
     <path class="leaf" d="M60 245 Q108 205 105 245 Q83 270 60 245Z"/>
     <g class="head">
      <g class="petals petal2">
       <ellipse cx="60" cy="29" rx="12" ry="28"/>
       <ellipse cx="60" cy="111" rx="12" ry="28"/>
       <ellipse cx="19" cy="70" rx="28" ry="12"/>
       <ellipse cx="101" cy="70" rx="28" ry="12"/>
       <ellipse cx="31" cy="41" rx="12" ry="28" transform="rotate(-45 31 41)"/>
       <ellipse cx="89" cy="41" rx="12" ry="28" transform="rotate(45 89 41)"/>
       <ellipse cx="31" cy="99" rx="12" ry="28" transform="rotate(45 31 99)"/>
       <ellipse cx="89" cy="99" rx="12" ry="28" transform="rotate(-45 89 99)"/>
      </g>
      <circle class="center" cx="60" cy="70" r="26"/>
      <g class="closedbud"><ellipse cx="60" cy="70" rx="13" ry="25"/></g>
     </g>
    </g></svg></div>

   <div class="sunflower"><svg viewBox="0 0 120 300">
    <g class="flower-sway">
     <path class="stem" d="M60 280 Q70 190 60 70"/>
     <path class="leaf" d="M63 210 Q110 170 108 210 Q85 235 63 210Z"/>
     <path class="leaf" d="M59 245 Q12 207 15 245 Q38 267 59 245Z"/>
     <g class="head">
      <g class="petals">
       <ellipse cx="60" cy="29" rx="12" ry="28"/>
       <ellipse cx="60" cy="111" rx="12" ry="28"/>
       <ellipse cx="19" cy="70" rx="28" ry="12"/>
       <ellipse cx="101" cy="70" rx="28" ry="12"/>
       <ellipse cx="31" cy="41" rx="12" ry="28" transform="rotate(-45 31 41)"/>
       <ellipse cx="89" cy="41" rx="12" ry="28" transform="rotate(45 89 41)"/>
       <ellipse cx="31" cy="99" rx="12" ry="28" transform="rotate(45 31 99)"/>
       <ellipse cx="89" cy="99" rx="12" ry="28" transform="rotate(-45 89 99)"/>
      </g>
      <circle class="center" cx="60" cy="70" r="26"/>
      <g class="closedbud"><ellipse cx="60" cy="70" rx="13" ry="25"/></g>
     </g>
    </g></svg></div>
  </div>

  <div id="step1">
   <div class="note">
    <div class="kicker">STEP ONE</div>
    <p>These little sunflowers are thirsty...</p>
    <p>Will you give them some water?</p>
   </div>
   <button class="action" id="waterBtn" onclick="waterFlowers()">
    💧 WATER THE FLOWERS
   </button>
  </div>

  <div id="step2" style="display:none">
   <div class="note">
    <div class="kicker">ONE LAST LITTLE THING</div>
    <p>They've had their water...</p>
    <p>But I think they're still waiting for something.</p>
    <p style="font-size:23px;color:#bd8434">Now give me your prettiest smile, Manisha! ☀️</p>
   </div>
   <button class="action" onclick="bloomFlowers()">
    😊 HERE'S MY SMILE
   </button>
  </div>

  <div id="final" style="display:none">
   <div class="final-title">
    Dekha Manisha...<br>
    tumhari smile ne khila diye ye flowers! ❤️
   </div>
   <div class="note">
    <div class="kicker">A LITTLE NOTE FOR YOU</div>
    <p>
     I know things became difficult, and I'm genuinely sorry
     that my actions played a part in it.
    </p>
    <p>
     I never wanted to be a reason for you to face any
     uncomfortable situation. You didn't deserve that.
    </p>
    <p>
     I can't undo what happened, but I can be more thoughtful
     going forward.
    </p>
    <p>
     These sunflowers are just a little reminder:
     keep smiling, because your smile makes things brighter.
    </p>
    <div style="font:italic 23px 'Playfair Display';color:#b77c36;margin-top:20px">
     Keep smiling, sunshine. 🌻
    </div>
   </div>
   <div class="subtitle">A little sunshine, made especially for you.</div>
  </div>
 </div>
</div>

<script>
function waterFlowers(){
 const garden=document.getElementById("garden");
 garden.classList.add("watering");

 const btn=document.getElementById("waterBtn");
 btn.disabled=true;
 btn.innerText="WATERING YOUR FLOWERS... 💧";

 for(let i=0;i<35;i++){
  const d=document.createElement("span");
  d.className="drop";
  d.style.left=(5+Math.random()*90)+"%";
  d.style.animationDelay=(Math.random()*1.3)+"s";
  d.style.animationDuration=(.7+Math.random()*.7)+"s";
  garden.appendChild(d);
 }

 setTimeout(()=>{
  garden.classList.remove("watering");
  document.getElementById("step1").style.display="none";
  document.getElementById("step2").style.display="block";
 },2500);
}

function bloomFlowers(){
 document.querySelectorAll(".head").forEach((flower,i)=>{
  setTimeout(()=>flower.classList.add("bloom"),i*230);
 });

 document.getElementById("step2").style.display="none";

 setTimeout(()=>{
  document.getElementById("final").style.display="block";
  for(let i=0;i<35;i++){
   const p=document.createElement("span");
   p.className="petal-fall";
   p.innerText="✿";
   p.style.left=Math.random()*100+"%";
   p.style.animationDelay=Math.random()*5+"s";
   p.style.animationDuration=(6+Math.random()*6)+"s";
   document.getElementById("scene").appendChild(p);
  }
  window.scrollTo({top:document.body.scrollHeight,behavior:"smooth"});
 },2100);
}
</script>
</body>
</html>
"""

components.html(html, height=1200, scrolling=True)
