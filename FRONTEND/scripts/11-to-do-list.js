// First small project
/* First take an empty array then fetch the input element using query selector and store its value in a variable and then just simply push it into the array and show it into the console
*/
const todoList=[];
function addTodo(){
    const inputElement=document.querySelector('.js-name-input');
    const task=inputElement.value
    todoList.push(task);
    console.log(todoList);
    // We also want after clicking the add button the value we enetered gets disappred from input box right now its right there and to add another value we have delete it
    inputElement.value='';
}

// There are two distinct reasons why const doesn't throw an error here—one for the array (todoList), and a different one for the variables inside the function (inputElement and name).

// 1. Why const todoList = [] allows .push(name)
// In JavaScript, arrays are objects under the hood. Just like with object1.name = 'Ishansh' earlier, const does not lock the contents inside the array; it only locks the memory reference (the pointer) stored in todoList.

// Allowed (Mutating the contents inside the same array):

// JavaScript
// todoList.push(name); // Adds items to the existing array at the same memory address
// Forbidden (Reassigning the variable to a brand-new array):

// JavaScript
// todoList = ['new item']; // TypeError: Assignment to constant variable.
// 2. Why const inputElement and const name don't clash across clicks
// Every single time you click the button and call addTodo(), JavaScript creates a brand-new function execution scope (a fresh stack frame in memory):

// Click 1: addTodo() runs 
// →
// → creates const name = "Gym" 
// →
// → pushes "Gym" 
// →
// → function finishes 
// →
// → inputElement and name are destroyed and garbage-collected from memory.

// Click 2: addTodo() runs again 
// →
// → creates a completely new const name = "Study" in a fresh scope 
// →
// → pushes "Study" 
// →
// → function finishes 
// →
// → destroyed again.

// Because those const variables only live for the split-second that addTodo() is executing, you are never reassigning an existing const—you are creating a brand-new const from scratch on every click.*/


// // Now in second small project we have to display the whole to do list each when we are clicking the button the works are being added inside the array and we have to display all array elements simply on the page and for this we will use loops because these tasks are accumulating every time we add one



