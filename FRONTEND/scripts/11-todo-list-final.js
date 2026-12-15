//Creating the final version of to do list int his we are typing a task in the imput element and we can add its due date and reneder task and its due date both on the screen
// We also have delete button wjhich will dletee that task from todo list and also from the page
const todoList=['gym','study']
renderTodolist();
function renderTodolist(){
    let todoListHTML='';
    for(let i=0;i<todoList.length;i++){
        const task=todoList[i];
        const html=`
        <p>
            ${todo}  
            <button onclick=
            todoList.splice(${i},1)
            renderTodolist()">DELETE</button>
        </p>`// Now we have generated the delete button for each task of the to do list similaray we can also generate the due date 
        // now we have to amkedeletee button functioning so we ahve to remove that specific task from the list for that we use splice function and then show the updated list on the page
    }

}
function addTodo(){
    const inputElement=document.querySelector('.js-input-name');
    const task=inputElement.value;
    todoList.push(task);
    inputElement.innerHTML='';
    renderTodolist();
}