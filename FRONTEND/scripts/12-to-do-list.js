const todoList = [{
  name: 'make dinner',
  dueDate: '2022-12-22'
}, {
  name: 'wash dishes',
  dueDate: '2022-12-22'
}];

renderTodoList();

function renderTodoList() {
  let todoListHTML = '';

  /*
    Just like before we changed regular function to arrow function.

    You don't need const todoObject = todoList[i]; because .forEach() automatically 
    extracts each element from the array and passes it straight into your callback 
    function as the first parameter (todoObject).

    Compare how the two loops retrieve the item:

    In a for loop (Manual Indexing):
    The loop only gives you an index counter (i = 0, i = 1, etc.). It has no idea 
    what is inside todoList, so you have to manually look up the item using bracket 
    notation: const todoObject = todoList[i];.

    In .forEach() (Automatic Passing):
    JavaScript loops through todoList internally and invokes your callback function 
    once for every element, passing two arguments automatically:
    - 1st parameter (todoObject): The actual element at the current position (todoList[0], then todoList[1]).
    - 2nd parameter (index): The current index (0, then 1).

    Under the hood, .forEach() is essentially doing const todoObject = todoList[index] 
    for you before running the body of your function.
  */
  todoList.forEach((todoObject, index) => {
    // const todoObject = todoList[i];
    const { name, dueDate } = todoObject;
    const html = `
      <div>${name}</div>
      <div>${dueDate}</div>
      <button onclick="
        todoList.splice(${index}, 1);
        renderTodoList();
      " class="delete-todo-button">Delete</button> 
    `;
    todoListHTML += html;
  });

  /*
    // Previous for-loop approach:
    for (let i = 0; i < todoList.length; i++) {
      const todoObject = todoList[i];
      // const name = todoObject.name;
      // const dueDate = todoObject.dueDate;
      const { name, dueDate } = todoObject;
      const html = `
        <div>${name}</div>
        <div>${dueDate}</div>
        <button onclick="
          todoList.splice(${i}, 1);
          renderTodoList();
        " class="delete-todo-button">Delete</button> 
      `;
      todoListHTML += html;
    }
  */

  document.querySelector('.js-todo-list')
    .innerHTML = todoListHTML;
}

function addTodo() {
  const inputElement = document.querySelector('.js-name-input');
  const name = inputElement.value;

  const dateInputElement = document.querySelector('.js-due-date-input');
  const dueDate = dateInputElement.value;

  todoList.push({
    // name: name,
    // dueDate: dueDate,
    name,
    dueDate
  });

  inputElement.value = '';

  renderTodoList();
}