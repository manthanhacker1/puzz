
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="The 7 Doors of Manisha",
    page_icon="🌹",
    layout="wide"
)

st.markdown("""
<style>
#MainMenu, footer, header {visibility:hidden;}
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
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600&family=DM+Sans:wght@400;500;600&family=Playfair+Display:ital,wght@0,500;0,600;1,500&display=swap');

*{box-sizing:border-box}
body{margin:0;background:#090d18;color:#f5e9d2;font-family:'DM Sans',sans-serif}
button{font-family:inherit;cursor:pointer}
#world{
 min-height:100vh;padding:28px 16px 60px;position:relative;overflow:hidden;
 background:radial-gradient(ellipse at 50% 100%,#29433b,transparent 55%),
 radial-gradient(ellipse at 15% 10%,#3a2948,transparent 40%),
 linear-gradient(160deg,#090d19,#131c2a 70%,#10221f);
}
#world:before{
 content:"";position:absolute;inset:0;pointer-events:none;opacity:.5;
 background-image:radial-gradient(1px 1px at 10% 15%,white,transparent),
 radial-gradient(2px 2px at 40% 8%,#e7d4a8,transparent),
 radial-gradient(1px 1px at 75% 23%,white,transparent),
 radial-gradient(2px 2px at 90% 55%,white,transparent),
 radial-gradient(1px 1px at 25% 68%,white,transparent);
}
.wrap{max-width:850px;margin:auto;position:relative;z-index:1}
.brand{font:11px Cinzel;letter-spacing:3px;color:#d7bd91;text-align:center}
.hero{text-align:center;padding:45px 8px 22px}
.kicker{font:11px Cinzel;letter-spacing:4px;color:#d4b989}
h1{font:500 clamp(38px,8vw,72px)/1.12 Cinzel;margin:17px 0;color:#f5e6c8}
h1 span{color:#d7b982}
.subtitle{max-width:570px;margin:auto;color:#b7bdc9;line-height:1.8;font-size:14px}
.divider{height:1px;max-width:240px;margin:24px auto;background:linear-gradient(90deg,transparent,#c4a66f,transparent)}
.panel{max-width:550px;margin:20px auto;padding:25px;border:1px solid #ffffff22;border-radius:17px;background:#ffffff09;text-align:center}
.gold{color:#e2c48d}
.mainbtn,.action{
 border:0;border-radius:30px;padding:13px 23px;
 background:linear-gradient(120deg,#e9d4a7,#b99461);
 color:#1a1a1b;font-weight:700;letter-spacing:1px;font-size:11px;
 transition:.2s;
}
.mainbtn:hover,.action:hover{transform:translateY(-2px);filter:brightness(1.1)}
.progressarea{max-width:550px;margin:25px auto}
.progtext{display:flex;justify-content:space-between;color:#c8b995;font-size:11px;letter-spacing:1px;margin-bottom:9px}
.track{height:5px;background:#ffffff16;border-radius:10px;overflow:hidden}
#progress{height:100%;width:0%;background:linear-gradient(90deg,#b68d51,#f1d9a1);transition:.5s}
.doors{display:grid;grid-template-columns:repeat(4,1fr);gap:13px;max-width:740px;margin:25px auto}
.door{
 min-height:165px;border:1px solid #bda06a55;border-radius:90px 90px 12px 12px;
 background:linear-gradient(150deg,#29303d,#151b27 65%,#242c35);
 color:#ead8b5;padding:15px 6px;transition:.3s;position:relative;
}
.door:before{content:"";position:absolute;inset:8px;border:1px solid #bda06a45;border-radius:80px 80px 7px 7px;pointer-events:none}
.door:hover:not(.locked){transform:translateY(-5px);border-color:#e3c58c}
.door .num{font:10px Cinzel;letter-spacing:2px;color:#bca77f}
.door .symbol{font-size:32px;display:block;margin:15px 0}
.door .name{font:11px Cinzel;letter-spacing:1px}
.door .status{display:block;font-size:10px;color:#a9b2ba;margin-top:9px}
.door.done{background:linear-gradient(150deg,#39453d,#1a2d2a);border-color:#a8bd91}
.door.done .status{color:#c9e5a9}
.door.locked{opacity:.4;cursor:not-allowed}
.door.current{border-color:#e6cb8e;box-shadow:0 0 25px #d9b76a22}
.instruction{text-align:center;color:#aeb5c0;font-size:12px;margin:20px}
#overlay{
 display:none;position:fixed;inset:0;z-index:10;background:#050810df;
 backdrop-filter:blur(9px);padding:16px;overflow:auto;
 align-items:center;justify-content:center;
}
.modal{
 width:min(100%,540px);padding:28px 20px;border-radius:20px;
 border:1px solid #c6a66b65;background:radial-gradient(ellipse at top,#343044,#141a26 65%);
 text-align:center;box-shadow:0 20px 80px #000a;
}
.modal-kicker{font:10px Cinzel;letter-spacing:3px;color:#d5b982}
.modal h2{font:500 28px Cinzel;color:#f2dfba}
.modal p{font-size:13px;line-height:1.8;color:#c1c7d0}
.textinput{width:min(100%,300px);padding:13px;border:1px solid #c7aa72;border-radius:9px;background:#0c111d;color:white;text-align:center;font-size:16px;letter-spacing:3px}
.choice{display:block;width:min(100%,340px);margin:10px auto;padding:13px;border:1px solid #ffffff30;border-radius:10px;background:#ffffff09;color:#e8deca}
.choice:hover{border-color:#e5c58a}
.tile{min-height:56px;border-radius:10px;border:1px solid #ffffff27;background:#ffffff0b;color:#e8d8b7;font-size:22px}
.gridgame{display:grid;grid-template-columns:repeat(4,1fr);gap:9px;max-width:330px;margin:18px auto}
.close{background:none;border:1px solid #ffffff30;color:#bdc3ca;border-radius:30px;padding:9px 17px;font-size:11px}
.feedback{min-height:28px;color:#e9c991;font-size:12px;margin:12px}
#finalroom{display:none;text-align:center;padding:25px 5px;animation:fade 1.3s ease}
@keyframes fade{from{opacity:0;transform:translateY(25px)}to{opacity:1;transform:translateY(0)}}
#finalroom h2{font:500 clamp(34px,7vw,55px) Cinzel;color:#f3dba9;margin:12px}
.finalbox{max-width:600px;margin:25px auto;padding:28px 22px;border:1px solid #d4b77a77;border-radius:18px;background:#ffffff0c}
.finalbox p{font:16px/1.9 'Playfair Display',serif;color:#e7d9c5}
.seal{font:11px Cinzel;letter-spacing:3px;color:#d5b77e;margin-top:20px}

/* Flower bouquet */
.bouquet{height:260px;max-width:460px;margin:20px auto 0;position:relative}
.bouquet svg{width:100%;height:100%;overflow:visible}
.stem{fill:none;stroke:#71956b;stroke-width:5;stroke-linecap:round;stroke-dasharray:250;stroke-dashoffset:250;animation:grow 2s ease forwards}
.leaf{fill:#547d5a;transform-box:fill-box;transform-origin:center;animation:leafopen 1.2s ease 1.2s both}
@keyframes grow{to{stroke-dashoffset:0}}
@keyframes leafopen{from{transform:scale(0)}to{transform:scale(1)}}
.rose{transform-box:fill-box;transform-origin:center;animation:bloom 1.4s cubic-bezier(.2,.8,.2,1) both}
.rose.r2{animation-delay:.35s}.rose.r3{animation-delay:.65s}
@keyframes bloom{from{transform:scale(.05) rotate(-30deg);opacity:0}to{transform:scale(1) rotate(0);opacity:1}}
.petals{fill:#b83255;stroke:#f08a9c;stroke-width:1.2}
.inner{fill:#e65c78;stroke:#f6a0a8;stroke-width:1}
.core{fill:#7d1c3d}
.petalfloat{position:absolute;color:#f3a7b7;animation:fall 7s linear infinite;pointer-events:none}
@keyframes fall{0%{transform:translateY(-20px) rotate(0);opacity:0}15%{opacity:.9}100%{transform:translateY(300px) rotate(240deg);opacity:0}}
.apology{
 max-width:590px;margin:20px auto;padding:30px 24px;
 border:1px solid #d9b7a45c;border-radius:18px;
 background:linear-gradient(145deg,#ffffff12,#ffffff05);
}
.apology h3{font:italic 29px 'Playfair Display';color:#f1cbd2;margin:5px 0 20px}
.apology p{font:16px/1.95 'Playfair Display';color:#e9dcd4}
.signature{font:italic 18px 'Playfair Display';color:#e7c5d1;margin-top:20px}
.softnote{font-size:11px;color:#aeb6bf;line-height:1.7;margin-top:20px}
#celebrateText{font:italic 17px 'Playfair Display';color:#e5cfa7;min-height:25px}
@media(max-width:600px){
 .doors{grid-template-columns:repeat(2,1fr);gap:10px}
 .door{min-height:150px}
 .hero{padding-top:30px}
 .bouquet{height:220px}
}
</style>
</head>
<body>
<div id="world">
 <div class="wrap">
  <div class="brand">✧ THE HIDDEN KINGDOM ✧</div>

  <div class="hero" id="hero">
   <div class="kicker">AN ADVENTURE CREATED FOR ONE PERSON</div>
   <h1>THE 7 DOORS<br><span>OF MANISHA</span></h1>
   <div class="subtitle">
    Seven doors. Seven little challenges. One final surprise.
    <br><span class="gold">The kingdom has been waiting for you.</span>
   </div>
   <div class="divider"></div>
  </div>

  <div class="panel" id="intro">
   <div class="gold" style="font:11px Cinzel;letter-spacing:3px">YOUR ADVENTURE BEGINS</div>
   <p style="font:19px 'Playfair Display';color:#e9ddc8">
    "Some doors lead to places. Others lead to little moments worth keeping."
   </p>
   <button class="mainbtn" onclick="begin()">ENTER THE KINGDOM</button>
  </div>

  <div id="gamearea" style="display:none">
   <div class="progressarea">
    <div class="progtext"><span>YOUR JOURNEY</span><span id="progresslabel">0 / 7 DOORS OPEN</span></div>
    <div class="track"><div id="progress"></div></div>
   </div>
   <div class="doors" id="doors"></div>
   <div class="instruction">Complete each challenge to unlock the next door.</div>
   <div id="toast" style="text-align:center;color:#d9c38e;font-size:12px"></div>
  </div>

  <div id="finalroom">
   <div class="kicker">THE LAST DOOR HAS OPENED</div>
   <h2>One Last Thing,<br>Manisha...</h2>
   <p class="subtitle">You made it to the end. But this final room isn't a challenge.</p>

   <div class="bouquet">
    <svg viewBox="0 0 460 270" role="img" aria-label="A bouquet of blooming red roses">
     <!-- stems -->
     <path class="stem" d="M230 250 Q220 180 115 68"/>
     <path class="stem" d="M230 250 Q230 160 230 48"/>
     <path class="stem" d="M230 250 Q245 170 345 75"/>
     <path class="stem" d="M230 250 Q180 185 175 115"/>
     <path class="stem" d="M230 250 Q285 180 295 125"/>
     <!-- leaves -->
     <path class="leaf" d="M190 190 Q130 145 145 190 Q163 213 190 190Z"/>
     <path class="leaf" d="M266 190 Q325 140 310 190 Q290 214 266 190Z"/>
     <path class="leaf" d="M210 215 Q165 190 176 220 Q193 238 210 215Z"/>
     <path class="leaf" d="M252 220 Q294 190 284 222 Q270 239 252 220Z"/>
     <path class="leaf" d="M143 112 Q100 85 110 122 Q125 139 143 112Z"/>
     <path class="leaf" d="M320 118 Q365 85 352 125 Q336 142 320 118Z"/>

     <!-- left rose -->
     <g class="rose r2" transform="translate(112 63)">
      <ellipse class="petals" rx="27" ry="23" transform="rotate(-25)"/>
      <ellipse class="petals" rx="25" ry="20" transform="rotate(35)"/>
      <ellipse class="petals" rx="20" ry="26" transform="rotate(75)"/>
      <ellipse class="inner" rx="15" ry="17" transform="rotate(-20)"/>
      <path class="core" d="M-8 -3 Q-2 -15 9 -7 Q17 3 3 12 Q-8 14 -8 -3Z"/>
     </g>

     <!-- centre rose -->
     <g class="rose" transform="translate(230 43)">
      <ellipse class="petals" rx="31" ry="26" transform="rotate(-20)"/>
      <ellipse class="petals" rx="28" ry="24" transform="rotate(40)"/>
      <ellipse class="petals" rx="25" ry="29" transform="rotate(85)"/>
      <ellipse class="petals" rx="24" ry="28" transform="rotate(130)"/>
      <ellipse class="inner" rx="17" ry="19" transform="rotate(-25)"/>
      <path class="core" d="M-9 -3 Q-3 -17 9 -8 Q18 3 3 13 Q-8 14 -9 -3Z"/>
     </g>

     <!-- right rose -->
     <g class="rose r3" transform="translate(347 70)">
      <ellipse class="petals" rx="27" ry="23" transform="rotate(-25)"/>
      <ellipse class="petals" rx="25" ry="20" transform="rotate(35)"/>
      <ellipse class="petals" rx="20" ry="26" transform="rotate(75)"/>
      <ellipse class="inner" rx="15" ry="17" transform="rotate(-20)"/>
      <path class="core" d="M-8 -3 Q-2 -15 9 -7 Q17 3 3 12 Q-8 14 -8 -3Z"/>
     </g>

     <!-- smaller roses -->
     <g class="rose r2" transform="translate(172 112) scale(.72)">
      <ellipse class="petals" rx="27" ry="23"/>
      <ellipse class="inner" rx="15" ry="17"/>
      <path class="core" d="M-8 -3 Q-2 -15 9 -7 Q17 3 3 12 Q-8 14 -8 -3Z"/>
     </g>
     <g class="rose r3" transform="translate(293 123) scale(.72)">
      <ellipse class="petals" rx="27" ry="23"/>
      <ellipse class="inner" rx="15" ry="17"/>
      <path class="core" d="M-8 -3 Q-2 -15 9 -7 Q17 3 3 12 Q-8 14 -8 -3Z"/>
     </g>

     <!-- ribbon -->
     <path d="M192 232 Q230 218 268 232 L255 252 Q230 242 205 252Z" fill="#b98a67" stroke="#e6c3a4"/>
     <path d="M210 238 Q185 253 185 265 Q211 260 222 242Z" fill="#d4a184"/>
     <path d="M250 238 Q275 253 275 265 Q249 260 238 242Z" fill="#d4a184"/>
    </svg>
   </div>

   <div class="apology">
    <div class="seal">A NOTE I WANTED YOU TO HAVE</div>
    <h3>I'm genuinely sorry.</h3>
    <p>
     I know things became difficult, and I feel bad that my actions
     played a part in putting you in that situation.
    </p>
    <p>
     I never wanted to become a reason for things to be difficult
     for you at home. I'm truly sorry for that.
    </p>
    <p>
     I can't change what happened, but I can be more thoughtful
     about my actions going forward. You deserved more care
     from me in that moment.
    </p>
    <p>
     I made these flowers because sometimes a simple
     "I'm sorry" deserves a little more effort.
    </p>
    <div class="signature">No pressure to say anything. Just wanted you to know. ❤️</div>
   </div>

   <div class="seal">A LITTLE GARDEN, JUST FOR YOU</div>
   <p id="celebrateText"></p>
   <button class="mainbtn" onclick="makeItBloom()">LET THE FLOWERS BLOOM</button>
   <div class="softnote">Made with care, especially for Manisha.</div>
  </div>
 </div>
</div>

<div id="overlay">
 <div class="modal">
  <div class="modal-kicker" id="doorlabel">DOOR 01</div>
  <h2 id="puzzletitle"></h2>
  <p id="puzzledesc"></p>
  <div id="challenge"></div>
  <div class="feedback" id="feedback"></div>
  <button class="close" onclick="closeModal()">RETURN TO THE KINGDOM</button>
 </div>
</div>

<script>
let unlocked=0,activeDoor=0;
let memoryCards=[],memoryOpen=[],matched=0,lock=false;
let seqIndex=0,chosenWords=[];
const symbols=["⌘","✦","◈","♜","❖","➤","♛"];
const names=["The Secret Code","The Odd One Out","The Memory Trial","The Riddle Room","The Memory Vault","The Hidden Path","The Final Message"];
const seq=["◆","●","▲","✦"];
const wordOrder=["YOU","MAKE","THIS","WORLD","BRIGHTER"];
const path=["RIGHT","DOWN","DOWN","RIGHT"];

function begin(){
 document.getElementById("intro").style.display="none";
 document.getElementById("gamearea").style.display="block";
 drawDoors();
}
function drawDoors(){
 let root=document.getElementById("doors");root.innerHTML="";
 for(let i=0;i<7;i++){
  let b=document.createElement("button");
  let done=i<unlocked,available=i===unlocked;
  b.className="door "+(done?"done ":"")+(available?"current ":"")+(i>unlocked?"locked":"");
  b.innerHTML=`<span class="num">DOOR 0${i+1}</span>
   <span class="symbol">${done?"✧":i>unlocked?"♙":symbols[i]}</span>
   <span class="name">${names[i]}</span>
   <span class="status">${done?"UNLOCKED":i>unlocked?"LOCKED":"OPEN CHALLENGE"}</span>`;
  b.onclick=()=>openDoor(i);
  root.appendChild(b);
 }
 document.getElementById("progress").style.width=(unlocked/7*100)+"%";
 document.getElementById("progresslabel").innerText=unlocked+" / 7 DOORS OPEN";
}
function openDoor(i){
 if(i>unlocked){document.getElementById("toast").innerText="One door at a time! Complete the previous challenge first.";return}
 activeDoor=i;
 document.getElementById("overlay").style.display="flex";
 document.getElementById("doorlabel").innerText="DOOR 0"+(i+1)+" • CHALLENGE";
 document.getElementById("feedback").innerText="";
 renderPuzzle(i);
}
function closeModal(){document.getElementById("overlay").style.display="none"}
function puzzle(title,desc,content){
 document.getElementById("puzzletitle").innerText=title;
 document.getElementById("puzzledesc").innerText=desc;
 document.getElementById("challenge").innerHTML=content;
}
function feedback(s){document.getElementById("feedback").innerText=s}
function solve(){
 unlocked=Math.max(unlocked,activeDoor+1);
 feedback("✧ DOOR UNLOCKED ✧");
 setTimeout(()=>{
  closeModal();
  if(unlocked===7){
   document.getElementById("gamearea").style.display="none";
   document.getElementById("hero").style.display="none";
   document.getElementById("finalroom").style.display="block";
   window.scrollTo({top:0,behavior:"smooth"});
   petals();
  }else{
   document.getElementById("toast").innerText="Well done! The next door is waiting.";
   drawDoors();
  }
 },950);
}
function renderPuzzle(i){
 if(i===0){
  puzzle("The Secret Code","The castle speaks backwards. Decode this word: THGIL.",
   `<div style="font:26px Cinzel;color:#e7ca94;letter-spacing:8px;margin:20px">T H G I L</div>
    <input class="textinput" id="answer" placeholder="ENTER CODE"><br>
    <button class="action" onclick="checkText()">UNLOCK</button>`);
 }
 if(i===1){
  puzzle("The Odd One Out","One symbol is different. Find it.",
   `<div style="display:grid;grid-template-columns:repeat(3,65px);gap:10px;justify-content:center;margin:20px">
   ${["✦","✦","✦","✦","✧","✦","✦","✦","✦"].map((s,n)=>`<button class="tile" onclick="oddPick(${n})">${s}</button>`).join("")}</div>`);
 }
 if(i===2){
  seqIndex=0;
  puzzle("The Memory Trial","Memorise the sequence. It will disappear. Then repeat it.",
   `<div id="sequence" style="font-size:32px;letter-spacing:10px;padding:20px;color:#f1d7a1">${seq.join(" ")}</div>
   <button class="action" id="ready" onclick="showSequence()">I'M READY</button><div id="seqinput"></div>`);
 }
 if(i===3){
  puzzle("The Riddle Room","I have cities but no houses, forests but no trees, and rivers but no water. What am I?",
   `<button class="choice" onclick="riddle(false)">A painting</button>
    <button class="choice" onclick="riddle(true)">A map</button>
    <button class="choice" onclick="riddle(false)">A book</button>
    <button class="choice" onclick="riddle(false)">A dream</button>`);
 }
 if(i===4){
  let deck=["☾","✦","♛","❀","☾","✦","♛","❀"].sort(()=>Math.random()-.5);
  memoryCards=deck;memoryOpen=[];matched=0;lock=false;
  puzzle("The Memory Vault","Find all four matching pairs. Flip two cards at a time.",
   `<div class="gridgame">${deck.map((s,n)=>`<button class="tile" id="card${n}" onclick="flipCard(${n})">?</button>`).join("")}</div>
   <div id="pairs" style="font-size:12px;color:#d8c18d">PAIRS FOUND: 0 / 4</div>`);
 }
 if(i===5){
  let steps=0;
  window.mazeStep=0;
  puzzle("The Hidden Path","Follow the correct directions to reach the exit.",
   `<p class="gold">RIGHT → DOWN → DOWN → RIGHT</p>
   <div style="display:flex;justify-content:center;gap:8px;flex-wrap:wrap;margin:20px">
   ${["UP","DOWN","LEFT","RIGHT"].map(d=>`<button class="tile" style="padding:12px" onclick="maze('${d}')">${d}</button>`).join("")}</div>
   <div id="mazestate">Find the path.</div>`);
 }
 if(i===6){
  chosenWords=[];
  puzzle("The Final Message","Arrange the words into the sentence that feels right.",
   `<div id="wordresult" style="min-height:45px;padding:12px;border-bottom:1px solid #ffffff40;color:#edce96;font:20px 'Playfair Display'"></div>
   <div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:18px auto">
   ${wordOrder.map((w,n)=>`<button class="choice" style="width:auto;display:inline-block" id="word${n}" onclick="addWord(${n})">${w}</button>`).join("")}</div>
   <button class="action" onclick="checkWords()">UNLOCK THE FINAL DOOR</button>
   <button class="close" onclick="resetWords()">RESET</button>`);
 }
}
function checkText(){
 if((document.getElementById("answer").value||"").trim().toUpperCase()==="LIGHT")solve();
 else feedback("Try reading the word from the other direction.");
}
function oddPick(n){
 if(n===4)solve();else feedback("Look closely at the shape.");
}
function showSequence(){
 document.getElementById("sequence").innerText="THE SEQUENCE HAS VANISHED";
 document.getElementById("ready").style.display="none";
 document.getElementById("seqinput").innerHTML=seq.map(s=>`<button class="tile" style="padding:12px;margin:5px" onclick="sequenceTap('${s}')">${s}</button>`).join("");
}
function sequenceTap(s){
 if(s===seq[seqIndex]){
  seqIndex++;feedback("Correct: "+seqIndex+" / 4");
  if(seqIndex===4)solve();
 }else{seqIndex=0;feedback("Not quite. Start the sequence again.");}
}
function riddle(yes){
 if(yes)solve();else feedback("Think of something that shows places.");
}
function flipCard(n){
 if(lock||memoryOpen.includes(n)||document.getElementById("card"+n).classList.contains("matched"))return;
 let b=document.getElementById("card"+n);b.innerText=memoryCards[n];b.classList.add("revealed");
 memoryOpen.push(n);
 if(memoryOpen.length===2){
  lock=true;let [a,c]=memoryOpen;
  if(memoryCards[a]===memoryCards[c]){
   document.getElementById("card"+a).classList.add("matched");
   document.getElementById("card"+c).classList.add("matched");
   matched++;document.getElementById("pairs").innerText="PAIRS FOUND: "+matched+" / 4";
   memoryOpen=[];lock=false;if(matched===4)solve();
  }else{
   setTimeout(()=>{
    document.getElementById("card"+a).innerText="?";
    document.getElementById("card"+c).innerText="?";
    document.getElementById("card"+a).classList.remove("revealed");
    document.getElementById("card"+c).classList.remove("revealed");
    memoryOpen=[];lock=false;
   },750);
  }
 }
}
function maze(d){
 if(d===path[window.mazeStep]){
  window.mazeStep++;
  document.getElementById("mazestate").innerText="PATH FOUND: "+window.mazeStep+" / 4";
  if(window.mazeStep===4)solve();
 }else{
  window.mazeStep=0;document.getElementById("mazestate").innerText="Dead end! Start again.";
 }
}
function addWord(n){
 let w=wordOrder[n];if(chosenWords.includes(w))return;
 chosenWords.push(w);document.getElementById("word"+n).style.opacity=".3";
 document.getElementById("wordresult").innerText=chosenWords.join(" ");
}
function resetWords(){
 chosenWords=[];document.getElementById("wordresult").innerText="";
 wordOrder.forEach((w,n)=>document.getElementById("word"+n).style.opacity="1");
}
function checkWords(){
 if(chosenWords.join(" ")===wordOrder.join(" "))solve();
 else feedback("Try rearranging the words.");
}
function petals(){
 const box=document.getElementById("finalroom");
 for(let i=0;i<18;i++){
  let p=document.createElement("span");p.className="petalfloat";p.innerText="✿";
  p.style.left=Math.random()*95+"%";
  p.style.top=Math.random()*100+"px";
  p.style.animationDelay=Math.random()*5+"s";
  box.appendChild(p);
 }
}
function makeItBloom(){
 petals();
 document.getElementById("celebrateText").innerText="A little more beauty in the world, just because you're in it. ❤️";
}
</script>
</body>
</html>
"""

components.html(html, height=1150, scrolling=True)
