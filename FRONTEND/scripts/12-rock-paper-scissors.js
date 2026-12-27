let score = JSON.parse(localStorage.getItem('score')) || {
  wins: 0,
  losses: 0,
  ties: 0
};

updateScoreElement();

/*
if (!score) {
  score = {
    wins: 0,
    losses: 0,
    ties: 0
  };
}
*/
document.querySelector('.js-rock-button').addEventListener('click',()=>{
  playGame('rock');
});
document.querySelector('.js-paper-button').addEventListener('click',()=>{
  playGame('paper');
});
document.querySelector('.js-scissors-button').addEventListener('click',()=>{
  playGame('scissors');
})
/* Now its time use eventlisteners as onkeydown if type r-> playermove is rock,
s-> scissors,
p-> paper */

document.body.addEventListener('keydown',(event)=>{
    console.log(event.key);
    if(event.key===r){
      playGame('rock');
    }
    else if(event.key===s){
      playGame('scissors');
    }
    else if (event.key === 'p') {
    playGame('paper');
  }

});
/*
  WHY WE WRAP playGame('scissors') IN AN ARROW FUNCTION:
  - addEventListener expects a FUNCTION REFERENCE (instructions to run later on click),
    NOT the return value of an already-executed function.
  - If we write: addEventListener('click', playGame('scissors')) -> the () calls playGame()
    IMMEDIATELY when the page loads, and passes its return value (undefined) to the listener,
    so clicking the button later does nothing.
  - By wrapping it in () => { playGame('scissors'); }, we pass a function object that waits
    and executes only when the user clicks.
  - Rule of thumb:
      * No arguments needed -> pass function name directly: .addEventListener('click', addTodo)
      * Arguments needed    -> wrap in arrow function: .addEventListener('click', () => playGame('scissors'))
*/

// document.querySelector('.js-scissors-button').addEventListener('click',  playGame('scissors'))
function playGame(playerMove) {
  const computerMove = pickComputerMove();

  let result = '';

  if (playerMove === 'scissors') {
    if (computerMove === 'rock') {
      result = 'You lose.';
    } else if (computerMove === 'paper') {
      result = 'You win.';
    } else if (computerMove === 'scissors') {
      result = 'Tie.';
    }

  } else if (playerMove === 'paper') {
    if (computerMove === 'rock') {
      result = 'You win.';
    } else if (computerMove === 'paper') {
      result = 'Tie.';
    } else if (computerMove === 'scissors') {
      result = 'You lose.';
    }
    
  } else if (playerMove === 'rock') {
    if (computerMove === 'rock') {
      result = 'Tie.';
    } else if (computerMove === 'paper') {
      result = 'You lose.';
    } else if (computerMove === 'scissors') {
      result = 'You win.';
    }
  }

  if (result === 'You win.') {
    score.wins += 1;
  } else if (result === 'You lose.') {
    score.losses += 1;
  } else if (result === 'Tie.') {
    score.ties += 1;
  }

  localStorage.setItem('score', JSON.stringify(score));

  updateScoreElement();

  document.querySelector('.js-result').innerHTML = result;

  document.querySelector('.js-moves').innerHTML = `You
<img src="images/${playerMove}-emoji.png" class="move-icon">
<img src="images/${computerMove}-emoji.png" class="move-icon">
Computer`;
}

function updateScoreElement() {
  document.querySelector('.js-score')
    .innerHTML = `Wins: ${score.wins}, Losses: ${score.losses}, Ties: ${score.ties}`;
}
// Now we have created the autoplay function byt we have to decide when to stop- we have to keep track when its autoplaying and when its not

let isAutoplaying=false;
let intervalId;

// const autoplay()=>{

// }
function autoplay(){
    // if(!isAutoplaying){
    //     intervalId=setInterval(function(){
    //     const playerMove=pickComputerMove();
    //     playGame(playerMove);
    // },1000);
    // isAutoplaying=true;
    // }
    //  Wrting thsi as an arrow function
    if(!isAutoplaying){
      intervalId=setInterval(()=>{
        const playerMove=pickComputerMove();
        playGame(playerMove);
      },1000);
    }

    //Now we need to stop this interval - how - setInterval actually returns an id and this id can be used to stop the interval
    else{
        clearInterval(intervalId);
        isAutoplaying=false;
    }
}
// Now when its auto playing and we click the button it will stop

function pickComputerMove() {
  const randomNumber = Math.random();

  let computerMove = '';

  if (randomNumber >= 0 && randomNumber < 1 / 3) {
    computerMove = 'rock';
  } else if (randomNumber >= 1 / 3 && randomNumber < 2 / 3) {
    computerMove = 'paper';
  } else if (randomNumber >= 2 / 3 && randomNumber < 1) {
    computerMove = 'scissors';
  }

  return computerMove;
}