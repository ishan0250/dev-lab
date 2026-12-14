// Now in second small project we have to display the whole to do list each when we are clicking the button the works are being added inside the array and we have to display all array elements simply on the page and for this we will use loops because these tasks are accumulating every time we add one
// So we loop through array and create html for each added task and show it on the html page using DOM
// const todoList=['gym','study'];
// let todoListHTML='';
// for(let i=0;i<todoList.length;i++){
//     const task=todoList[i];
//     const html=`<p>${task}</p>`;// Now we have to  combine all the html created for each task present in tthe array and put it on the web page
//     todoListHTML+=html;
    
// }
// console.log(todoListHTML);//<p>gym</p><p>study</p>  generated paragraph element for each task 
// // Now to put this on the page we have to create a new html element alled div
// document.querySelector('.js-todo-list').innerHTML=todoListHTML;
// NOW lets create a Function to do this
const todoList=['Study','Gym']
renderTodolist();

function renderTodolist(){
    let todoListHTML='';
    for(let i=0;i<todoList.length;i++){
        const work=todoList[i];
        const html=`<p>${work}</p>`;
        todoListHTML+=html;
    }
    document.querySelector('.js-todo-list').innerHTML=todoListHTML;
} 
function addTodo(){
    const inputElement=document.querySelector('.js-input-name');
    const task=inputElement.value;
    todoList.push(task);
    console.log(todoList);
    inputElement.value='';
    renderTodolist();
}