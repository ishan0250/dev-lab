//Creating the final version of to do list in this we are typing a task in the imput element and we can add its due date and reneder task and its due date both on the screen
// We also have delete button which will dletee that task from todo list and also from the page
const todoList=[{
    name:'Finish-js-course',
    dueDate:'2026-12-27'},
    {
        name:'Finish the backend',
        dueDate:'2027-01-02'
    }
]

// Now to list is an array of objects and each task is an object with two properties name and a duedate, also have to make changes in the loop
renderTodolist();
// Rendering current to dolist when page loads(even if its empty)
// Now that delete button is added- we need to group each task with its due-date and we can do that by using an object
// function renderTodolist(){
//     let todoListHTML='';
//     for(let i=0;i<todoList.length;i++){
//         const task=todoList[i];
//         const html=`
//         <p> 
//             ${task}
//             <button onclick="
//                 todoList.splice(${i},1);
//                 renderTodolist();
//             ">Delete</button>
//         </p>`;
//         todoListHTML+=html;
//     }
//     document.querySelector('.js-todo-list').innerHTML=todoListHTML;

// }
function renderTodolist(){
    let todoListHTML='';
    for(let i=0;i<todoList.length;i++){
        const todoObject=todoList[i];
        //const name=todoObject.name;
        //const dueDate=todoObject.dueDate;
        const{name,dueDate}=todoObject;

        //using shorthand peoperty when variable name and property name is same 
        // const html=`
        // <p>
        //     ${name}   ${dueDate}
        //     <button onclick="
        //         todoList.splice(${i},1);
        //         renderTodolist();
        //     ">Delete</button>
        // </p>
        // `
        // After displaying grid what is happening that each to do task is a paragraph and one paragraph going to be in first column , second in second cloumn and so on

        // But what we want is name of the task go into first column and all the dates inside the second cloumn and and delete button in third column so, we have to sepeatre all three into nto three seperate elements instead of one paragraph
        const html=`
            <div>${name}</div>
            <div>${dueDate}</div>
            <button onclick="
                todoList.splice(${i},1);
                renderTodolist();
           " class="delete-todo-button">Delete</button>
        `;
        todoListHTML+=html;
        // The reason we use grid because it doesnt have any defaultstyling its just a container
        document.querySelector('.js-todo-list').innerHTML=todoListHTML;
    }
}
// Now that todolist is an object we also hacve to make changes in the addTodo() function


//  WE also have to put input todo task and duedate into grid
function addTodo(){
    const inputElement=document.querySelector('.js-input-name');
    const name=inputElement.value;
    const dateElement=document.querySelector('.js-input-dueDate');
    const dueDate=dateElement.value;

    todoList.push({
        //name:name,
        //dueDate:dueDate
        name,
        dueDate

        //using shorthand property
    });
    inputElement.value='';
    dateElement.value='';
    renderTodolist();
}