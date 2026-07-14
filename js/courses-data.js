const COURSES = {
  "html": {
    title: "HTML Course for Beginners", img: "img/course-1.jpg", rating: 4.55, learners: "5.8L+",
    level: "Beginner", duration: "2.0 Hrs", price: "Free", instructor: "Zoe Bachman",
    description: "Learn HTML basics — the foundation for building web pages. Add text, images, videos, forms and more.",
    skills: ["Structure pages with HTML", "Present data with tables", "Build forms", "Semantic HTML"],
    masterQuiz: {
      duration: 600,
      quiz: [
        { q: "Which of the following elements is block-level by default but doesn't have semantic meaning?", opts: ["<div>","<span>","<article>","<section>"], ans: 0 },
        { q: "What is the correct way to refer to an external style sheet named 'style.css' in HTML5?", opts: ["<link rel=\"stylesheet\" type=\"text/css\" href=\"style.css\">","<style src=\"style.css\">","<stylesheet>style.css</stylesheet>","<link href=\"style.css\">"], ans: 0 },
        { q: "Which HTML5 attribute specifies that an input field must be filled out, and what happens if it's empty?", opts: ["validate - warns user","required - prevents submission","mandatory - server rejects","needed - nothing happens"], ans: 1 },
        { q: "What is the semantic purpose of <figure> and <figcaption>?", opts: ["Table title","Group self-contained content with a caption","Code snippets","Mathematical formulas"], ans: 1 },
        { q: "Which HTML tag is used to define an internal style sheet?", opts: ["<css>", "<script>", "<style>", "<link>"], ans: 2 },
        { q: "Which attribute is used to provide an alternate text for an image?", opts: ["title", "alt", "src", "href"], ans: 1 },
        { q: "How can you open a link in a new tab/browser window?", opts: ["<a href='url' target='new'>", "<a href='url' target='_blank'>", "<a href='url' new>", "<a href='url' target='blank'>"], ans: 1 },
        { q: "Which HTML element is used to specify a footer for a document or section?", opts: ["<bottom>", "<section>", "<footer>", "<form>"], ans: 2 },
        { q: "In HTML, onblur and onfocus are:", opts: ["HTML elements", "Style attributes", "Event attributes", "Pseudo-classes"], ans: 2 },
        { q: "Which input type defines a slider control?", opts: ["range", "slider", "search", "controls"], ans: 0 }
      ]
    },
    topics: [
      { title: "Introduction to HTML", notes: "HTML stands for HyperText Markup Language. It is the standard language for creating web pages.\n\n**Key Concepts:**\n- HTML elements are the building blocks of web pages\n- Elements are represented by tags like <h1>, <p>, <div>\n- Tags usually come in pairs: opening <tag> and closing </tag>\n- The <!DOCTYPE html> declaration defines the document type\n- The <html> element is the root of an HTML page\n- The <head> contains metadata, the <body> contains visible content",
        video: "https://www.youtube.com/watch?v=qz0aGYrrlhU",
        quiz: [
          { q: "What does HTML stand for?", opts: ["Hyper Text Markup Language","High Tech Modern Language","Hyper Transfer Markup Language","Home Tool Markup Language"], ans: 0 },
          { q: "Which tag is used for the largest heading?", opts: ["<heading>","<h6>","<h1>","<head>"], ans: 2 },
          { q: "Which element contains the visible page content?", opts: ["<head>","<body>","<html>","<meta>"], ans: 1 }
        ]
      },
      { title: "HTML Document Standards", notes: "Every HTML document should follow a standard structure.\n\n**Standard Structure:**\n```\n<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n  <meta charset=\"UTF-8\">\n  <title>Page Title</title>\n</head>\n<body>\n  Content here\n</body>\n</html>\n```\n\n**Important Tags:**\n- `<meta charset>` sets character encoding\n- `<title>` sets the browser tab title\n- `<link>` connects external stylesheets\n- `<script>` adds JavaScript",
        video: "https://www.youtube.com/watch?v=salY_Sm6mv4",
        quiz: [
          { q: "What does DOCTYPE declare?", opts: ["The document type","The author","The style","The script"], ans: 0 },
          { q: "Where does the <title> tag go?", opts: ["<body>","<footer>","<head>","<div>"], ans: 2 }
        ]
      },
      { title: "HTML Tables", notes: "Tables organize data into rows and columns.\n\n**Table Tags:**\n- `<table>` — defines the table\n- `<tr>` — table row\n- `<th>` — table header cell\n- `<td>` — table data cell\n- `<thead>`, `<tbody>`, `<tfoot>` — semantic sections\n\n**Attributes:**\n- `colspan` — span multiple columns\n- `rowspan` — span multiple rows\n- `border` — add borders (use CSS instead)",
        video: "https://www.youtube.com/watch?v=iDA0kF5lrVk",
        quiz: [
          { q: "Which tag defines a table row?", opts: ["<td>","<tr>","<th>","<table>"], ans: 1 },
          { q: "Which tag is for header cells?", opts: ["<th>","<td>","<head>","<hr>"], ans: 0 }
        ]
      },
      { title: "HTML Forms & Validation", notes: "Forms collect user input and send it to a server.\n\n**Form Elements:**\n- `<form>` — wraps all form elements\n- `<input>` — text, email, password, checkbox, radio, etc.\n- `<textarea>` — multi-line text\n- `<select>` and `<option>` — dropdown menus\n- `<button>` — submit button\n- `<label>` — labels for inputs\n\n**Validation Attributes:**\n- `required` — field must be filled\n- `minlength` / `maxlength` — text length limits\n- `pattern` — regex pattern matching\n- `type=\"email\"` — validates email format",
        video: "https://www.youtube.com/watch?v=fNcJuPIZ2WE",
        quiz: [
          { q: "Which input type creates a password field?", opts: ["text","secret","password","hidden"], ans: 2 },
          { q: "Which attribute makes a field mandatory?", opts: ["required","mandatory","needed","must"], ans: 0 }
        ]
      }
    ]
  },
  "css": {
    title: "Front End Development - CSS", img: "img/course-2.jpg", rating: 4.55, learners: "5.2L+",
    level: "Beginner", duration: "4.0 Hrs", price: "₹199", instructor: "Alex Rivera",
    description: "Master CSS to style beautiful, responsive web pages. Learn selectors, layouts, flexbox, grid and animations.",
    skills: ["CSS Selectors & Properties", "Flexbox & Grid", "Responsive Design", "Animations"],
    masterQuiz: {
      duration: 600,
      quiz: [
        { q: "Which selector has the highest specificity?", opts: ["#id .class element","style=\"...\" (inline)","div p.class",".class #id"], ans: 1 },
        { q: "If flex container has 'align-items: center' & 'justify-content: space-between', how are children positioned?", opts: ["Centered vertically, spaced horizontally","Centered horizontally, spaced vertically","Centered on both axes","Stretched to fill"], ans: 0 },
        { q: "Difference between 'opacity: 0' and 'visibility: hidden'?", opts: ["They are the same","Opacity removes from flow","Both keep space, but visibility prevents clicks while opacity:0 registers clicks","Visibility removes from flow"], ans: 2 },
        { q: "If box-sizing is 'border-box', what does width apply to?", opts: ["Content only","Content + padding","Content + padding + border","Content + margin"], ans: 2 },
        { q: "How do you make each word in a text start with a capital letter?", opts: ["text-style: capitalize", "transform: capitalize", "text-transform: capitalize", "font-weight: capitalize"], ans: 2 },
        { q: "Which CSS property controls the text size?", opts: ["text-style", "font-style", "font-size", "text-size"], ans: 2 },
        { q: "What is the default value of the position property?", opts: ["relative", "fixed", "absolute", "static"], ans: 3 },
        { q: "How do you select elements with class name 'test'?", opts: ["#test", "*test", ".test", "test"], ans: 2 },
        { q: "Which CSS property is used to change the background color?", opts: ["color", "bgcolor", "background-color", "bg-color"], ans: 2 },
        { q: "What does `rem` unit refer to?", opts: ["Root em", "Relative em", "Responsive em", "Regular em"], ans: 0 }
      ]
    },
    topics: [
      { title: "CSS Basics & Selectors", notes: "CSS (Cascading Style Sheets) controls the visual presentation of HTML.\n\n**Ways to add CSS:**\n1. Inline: `style=\"color:red\"`\n2. Internal: `<style>` tag in `<head>`\n3. External: `<link rel=\"stylesheet\" href=\"style.css\">`\n\n**Selectors:**\n- Element: `p { }` — all paragraphs\n- Class: `.myclass { }` — elements with class\n- ID: `#myid { }` — element with ID\n- Descendant: `div p { }` — p inside div\n- Pseudo-class: `a:hover { }` — on hover",
        video: "https://www.youtube.com/watch?v=1PnVor36_40",
        quiz: [
          { q: "What does CSS stand for?", opts: ["Cascading Style Sheets","Computer Style Sheets","Creative Style System","Colorful Style Sheets"], ans: 0 },
          { q: "Which selector targets a class?", opts: ["#name",".name","*name","@name"], ans: 1 }
        ]
      },
      { title: "Box Model & Layout", notes: "Every HTML element is a box with content, padding, border, and margin.\n\n**Box Model:**\n- Content — the actual text/image\n- Padding — space inside the border\n- Border — the edge of the element\n- Margin — space outside the border\n\n**Display Types:**\n- `block` — takes full width\n- `inline` — only takes needed width\n- `inline-block` — inline but accepts width/height\n- `none` — hidden",
        video: "https://www.youtube.com/watch?v=rIO5326FgPE",
        quiz: [
          { q: "What is between content and border?", opts: ["Margin","Padding","Space","Gap"], ans: 1 },
          { q: "Which display takes full width?", opts: ["inline","inline-block","block","flex"], ans: 2 }
        ]
      },
      { title: "Flexbox", notes: "Flexbox is a one-dimensional layout method for arranging items in rows or columns.\n\n**Container Properties:**\n- `display: flex` — enables flexbox\n- `flex-direction` — row | column\n- `justify-content` — main axis alignment\n- `align-items` — cross axis alignment\n- `flex-wrap` — wrap items\n- `gap` — space between items\n\n**Item Properties:**\n- `flex-grow` — grow factor\n- `flex-shrink` — shrink factor\n- `align-self` — override alignment",
        video: "https://www.youtube.com/watch?v=JJSoEo8JSnc",
        quiz: [
          { q: "Which property enables flexbox?", opts: ["display: flex","position: flex","layout: flex","flex: true"], ans: 0 },
          { q: "justify-content aligns on which axis?", opts: ["Cross axis","Main axis","Both","Neither"], ans: 1 }
        ]
      },
      { title: "Responsive Design & Media Queries", notes: "Make websites look great on all screen sizes.\n\n**Key Concepts:**\n- Viewport meta tag: `<meta name=\"viewport\" content=\"width=device-width\">`\n- Use relative units: %, em, rem, vw, vh\n- Media queries change styles at breakpoints\n\n**Media Query Syntax:**\n```css\n@media (max-width: 768px) {\n  .sidebar { display: none; }\n  .content { width: 100%; }\n}\n```\n\n**Common Breakpoints:**\n- Mobile: < 576px\n- Tablet: 576px–768px\n- Desktop: > 992px",
        video: "https://www.youtube.com/watch?v=srvUrASNj0s",
        quiz: [
          { q: "Which unit is relative to the viewport width?", opts: ["px","em","vw","%"], ans: 2 },
          { q: "Media queries change styles based on?", opts: ["Browser type","Screen size","Language","Speed"], ans: 1 }
        ]
      }
    ]
  },
  "javascript": {
    title: "Introduction to JavaScript", img: "img/course-3.jpg", rating: 4.46, learners: "76L+",
    level: "Beginner", duration: "2.5 Hrs", price: "Free", instructor: "Maya Chen",
    description: "Learn JavaScript fundamentals — variables, functions, DOM manipulation, and event handling.",
    skills: ["Variables & Data Types", "Functions & Scope", "DOM Manipulation", "Event Handling"],
    masterQuiz: {
      duration: 600,
      quiz: [
        { q: "What is the output of: console.log(typeof null)?", opts: ["'null'","'object'","'undefined'","throws error"], ans: 1 },
        { q: "Which describes closures in JavaScript?", opts: ["Blocks async execution","Function bundled with lexical environment","Clears memory leaks","New ES6 type"], ans: 1 },
        { q: "How does event delegation work in the DOM?", opts: ["Web Workers","Parent handles events for children via bubbling","Cancels defaults","Prevents bubbling"], ans: 1 },
        { q: "What happens when declaring 'let' inside a block?", opts: ["Hoisted to top of function","Global variable","Only accessible within that block","Syntax error"], ans: 2 },
        { q: "Which method converts JSON data to a JavaScript object?", opts: ["JSON.stringify()", "JSON.parse()", "JSON.toObject()", "JSON.convert()"], ans: 1 },
        { q: "What is the correct syntax for a 'for' loop?", opts: ["for (i <= 5; i++)", "for (i = 0; i <= 5; i++)", "for i = 1 to 5", "for (i = 0; i <= 5)"], ans: 1 },
        { q: "How can you add a comment in a JavaScript?", opts: ["//This is a comment", "<!--This is a comment-->", "'This is a comment", "*This is a comment*"], ans: 0 },
        { q: "Which event occurs when the user clicks on an HTML element?", opts: ["onmouseclick", "onchange", "onmouseover", "onclick"], ans: 3 },
        { q: "Is JavaScript case-sensitive?", opts: ["Yes", "No", "Only for variables", "Only for functions"], ans: 0 },
        { q: "How do you declare a JavaScript variable?", opts: ["var carName;", "variable carName;", "v carName;", "declare carName;"], ans: 0 }
      ]
    },
    topics: [
      { title: "Variables & Data Types", notes: "JavaScript variables store data values.\n\n**Declaring Variables:**\n- `let` — block-scoped, reassignable\n- `const` — block-scoped, not reassignable\n- `var` — function-scoped (avoid in modern JS)\n\n**Data Types:**\n- String: `\"hello\"` or `'hello'`\n- Number: `42`, `3.14`\n- Boolean: `true`, `false`\n- Null: `null` (intentionally empty)\n- Undefined: `undefined` (not assigned)\n- Array: `[1, 2, 3]`\n- Object: `{name: \"John\", age: 25}`",
        video: "https://www.youtube.com/watch?v=W6NZfCO5SIk",
        quiz: [
          { q: "Which keyword declares a constant?", opts: ["let","var","const","fix"], ans: 2 },
          { q: "What type is 'hello'?", opts: ["Number","Boolean","String","Array"], ans: 2 }
        ]
      },
      { title: "Functions", notes: "Functions are reusable blocks of code.\n\n**Function Declaration:**\n```js\nfunction greet(name) {\n  return \"Hello, \" + name;\n}\n```\n\n**Arrow Functions (ES6):**\n```js\nconst greet = (name) => \"Hello, \" + name;\n```\n\n**Key Concepts:**\n- Parameters vs Arguments\n- Return values\n- Default parameters\n- Scope: local vs global variables\n- Callbacks: passing functions as arguments",
        video: "https://www.youtube.com/watch?v=xUI5Tsl2JpY",
        quiz: [
          { q: "What keyword returns a value from a function?", opts: ["output","return","give","send"], ans: 1 },
          { q: "Arrow functions use which syntax?", opts: ["->","=>",">>","~>"], ans: 1 }
        ]
      },
      { title: "DOM Manipulation", notes: "The DOM (Document Object Model) lets JavaScript access and change HTML.\n\n**Selecting Elements:**\n- `document.getElementById('id')`\n- `document.querySelector('.class')`\n- `document.querySelectorAll('tag')`\n\n**Modifying Elements:**\n- `.textContent` — change text\n- `.innerHTML` — change HTML\n- `.style.color` — change CSS\n- `.classList.add()` / `.remove()` / `.toggle()`\n\n**Creating Elements:**\n- `document.createElement('div')`\n- `parent.appendChild(child)`",
        video: "https://www.youtube.com/watch?v=y17RuWkWdn8",
        quiz: [
          { q: "What does DOM stand for?", opts: ["Document Object Model","Data Object Method","Document Order Module","Digital Output Model"], ans: 0 },
          { q: "Which method selects by ID?", opts: ["querySelector","getElementsByClassName","getElementById","getElement"], ans: 2 }
        ]
      },
      { title: "Events & Event Handling", notes: "Events are actions that happen in the browser — clicks, key presses, form submissions.\n\n**Adding Event Listeners:**\n```js\nbutton.addEventListener('click', function() {\n  alert('Clicked!');\n});\n```\n\n**Common Events:**\n- `click` — mouse click\n- `submit` — form submission\n- `keydown` / `keyup` — keyboard\n- `mouseover` / `mouseout` — hover\n- `load` — page loaded\n- `input` — form field changed\n\n**Event Object:**\n- `event.target` — the clicked element\n- `event.preventDefault()` — stop default behavior",
        video: "https://www.youtube.com/watch?v=XF1_MlZ5l6M",
        quiz: [
          { q: "Which method adds an event listener?", opts: ["onClick","addEvent","addEventListener","onEvent"], ans: 2 },
          { q: "event.preventDefault() does what?", opts: ["Stops propagation","Stops default behavior","Removes element","Logs event"], ans: 1 }
        ]
      }
    ]
  },
  "python": {
    title: "Python Programming", img: "img/course-4.jpg", rating: 3.54, learners: "3.3L+",
    level: "Beginner", duration: "3.0 Hrs", price: "₹299", instructor: "Dr. Raj Patel",
    description: "Learn Python from scratch — variables, loops, functions, data structures and file handling.",
    skills: ["Python Syntax", "Data Structures", "Functions & Modules", "File I/O"],
    masterQuiz: {
      duration: 600,
      quiz: [
        { q: "Difference between list and tuple?", opts: ["Lists are immutable","Tuples only store numbers","Lists are mutable, tuples immutable","They are identical"], ans: 2 },
        { q: "What does '*args' allow in a function?", opts: ["Arbitrary keyword args","Arbitrary positional args","Pointers only","Multiplies args"], ans: 1 },
        { q: "Which data structure has O(1) average lookup?", opts: ["List","Tuple","Set/Dictionary","String"], ans: 2 },
        { q: "What does 'yield' do?", opts: ["Exits program","Pauses function, creates generator","Yields CPU time","Throws exception"], ans: 1 },
        { q: "How do you create a variable with the numeric value 5?", opts: ["x = int(5)", "x = 5", "Both a and b", "None of the above"], ans: 2 },
        { q: "What is the correct file extension for Python files?", opts: [".pyt", ".pt", ".pyth", ".py"], ans: 3 },
        { q: "How do you insert COMMENTS in Python code?", opts: ["/*This is a comment*/", "//This is a comment", "#This is a comment", "<!--This is a comment-->"], ans: 2 },
        { q: "Which operator is used to multiply numbers?", opts: ["x", "%", "*", "#"], ans: 2 },
        { q: "Which method can be used to remove any whitespace from both the beginning and the end of a string?", opts: ["ptrim()", "trim()", "strip()", "len()"], ans: 2 },
        { q: "Which statement is used to stop a loop?", opts: ["exit", "return", "stop", "break"], ans: 3 }
      ]
    },
    topics: [
      { title: "Python Basics & Syntax", notes: "Python is a high-level, interpreted programming language known for its readability.\n\n**Key Features:**\n- Indentation-based blocks (no curly braces)\n- Dynamic typing\n- Interpreted (no compilation needed)\n\n**Basic Syntax:**\n```python\n# Variables\nname = \"Utkarsh\"\nage = 21\nis_student = True\n\n# Print\nprint(f\"Hello, {name}!\")\n\n# Input\nuser_input = input(\"Enter value: \")\n\n# Conditional\nif age >= 18:\n    print(\"Adult\")\nelse:\n    print(\"Minor\")\n```",
        video: "https://www.youtube.com/watch?v=kqtD5dpn9C8",
        quiz: [
          { q: "Python uses what for code blocks?", opts: ["Curly braces","Parentheses","Indentation","Semicolons"], ans: 2 },
          { q: "Which function outputs text?", opts: ["echo","console.log","print","write"], ans: 2 }
        ]
      },
      { title: "Loops & Control Flow", notes: "Loops repeat code; control flow directs execution.\n\n**For Loop:**\n```python\nfor i in range(5):\n    print(i)  # 0,1,2,3,4\n\nfor item in [\"a\",\"b\",\"c\"]:\n    print(item)\n```\n\n**While Loop:**\n```python\ncount = 0\nwhile count < 5:\n    print(count)\n    count += 1\n```\n\n**Control:**\n- `break` — exit loop\n- `continue` — skip iteration\n- `pass` — do nothing placeholder",
        video: "https://www.youtube.com/watch?v=94UHCEmprCY",
        quiz: [
          { q: "Which keyword exits a loop early?", opts: ["stop","exit","break","end"], ans: 2 },
          { q: "range(3) produces?", opts: ["1,2,3","0,1,2","0,1,2,3","1,2"], ans: 1 }
        ]
      },
      { title: "Functions & Modules", notes: "Functions organize reusable code.\n\n```python\ndef greet(name, greeting=\"Hello\"):\n    return f\"{greeting}, {name}!\"\n\nresult = greet(\"Utkarsh\")\nprint(result)  # Hello, Utkarsh!\n```\n\n**Modules:**\n```python\nimport math\nprint(math.sqrt(16))  # 4.0\n\nfrom random import randint\nprint(randint(1, 10))\n```\n\n**Lambda Functions:**\n```python\nsquare = lambda x: x ** 2\nprint(square(5))  # 25\n```",
        video: "https://www.youtube.com/watch?v=9Os0o3wzS_I",
        quiz: [
          { q: "Which keyword defines a function?", opts: ["func","function","def","define"], ans: 2 },
          { q: "Lambda creates what kind of function?", opts: ["Named","Anonymous","Recursive","Generator"], ans: 1 }
        ]
      },
      { title: "Data Structures", notes: "Python has powerful built-in data structures.\n\n**List** (ordered, mutable):\n```python\nfruits = [\"apple\", \"banana\"]\nfruits.append(\"cherry\")\n```\n\n**Dictionary** (key-value pairs):\n```python\nstudent = {\"name\": \"Utkarsh\", \"age\": 21}\nprint(student[\"name\"])\n```\n\n**Tuple** (ordered, immutable):\n```python\ncoords = (10, 20)\n```\n\n**Set** (unique values):\n```python\nunique = {1, 2, 3, 2}  # {1, 2, 3}\n```",
        video: "https://www.youtube.com/watch?v=W8KRzm-HUcc",
        quiz: [
          { q: "Which data structure uses key-value pairs?", opts: ["List","Tuple","Dictionary","Set"], ans: 2 },
          { q: "Tuples are?", opts: ["Mutable","Immutable","Unordered","Empty"], ans: 1 }
        ]
      }
    ]
  },
  "sql": {
    title: "SQL for Data Science", img: "img/course-5.jpg", rating: 4.54, learners: "1.3L+",
    level: "Intermediate", duration: "5.0 Hrs", price: "Free", instructor: "Sarah Mitchell",
    description: "Master SQL queries for data analysis — SELECT, JOIN, GROUP BY, subqueries and window functions.",
    skills: ["SQL Queries", "JOINs", "Aggregations", "Subqueries"],
    topics: [
      { title: "SQL Basics & SELECT", notes: "SQL (Structured Query Language) is used to manage and query relational databases.\n\n**Basic Commands:**\n- `SELECT` — retrieve data\n- `FROM` — specify table\n- `WHERE` — filter rows\n- `ORDER BY` — sort results\n- `LIMIT` — restrict rows returned\n\n**Examples:**\n```sql\nSELECT name, age FROM students WHERE age > 18 ORDER BY name;\n```",
        video: "https://www.youtube.com/watch?v=HXV3zeQKqGY", quiz: [
          { q: "Which clause filters rows?", opts: ["SELECT","FROM","WHERE","ORDER BY"], ans: 2 },
          { q: "SQL stands for?", opts: ["Structured Query Language","Simple Query Language","Standard Query Logic","System Query Language"], ans: 0 }
      ]},
      { title: "JOINs", notes: "JOINs combine rows from two or more tables based on related columns.\n\n**Types:**\n- `INNER JOIN` — matching rows in both tables\n- `LEFT JOIN` — all from left + matching from right\n- `RIGHT JOIN` — all from right + matching from left\n- `FULL OUTER JOIN` — all rows from both tables\n\n```sql\nSELECT s.name, c.title FROM students s INNER JOIN courses c ON s.course_id = c.id;\n```",
        video: "https://www.youtube.com/watch?v=9yeOJ0ZMUYw", quiz: [
          { q: "INNER JOIN returns?", opts: ["All rows","Only matching rows","Left table only","Right table only"], ans: 1 },
          { q: "LEFT JOIN includes all rows from?", opts: ["Right table","Both tables","Left table","Neither"], ans: 2 }
      ]},
      { title: "GROUP BY & Aggregations", notes: "Aggregate functions summarize data across groups.\n\n**Functions:** COUNT(), SUM(), AVG(), MIN(), MAX()\n\n```sql\nSELECT department, COUNT(*) as total, AVG(salary) as avg_sal\nFROM employees GROUP BY department HAVING COUNT(*) > 5;\n```\n\n- `GROUP BY` groups rows with same values\n- `HAVING` filters groups (like WHERE for groups)",
        video: "https://www.youtube.com/watch?v=QGFkMsivKKU", quiz: [
          { q: "Which function counts rows?", opts: ["SUM()","COUNT()","TOTAL()","NUM()"], ans: 1 },
          { q: "HAVING filters what?", opts: ["Rows","Columns","Groups","Tables"], ans: 2 }
      ]}
    ]
  },
  "chatgpt": {
    title: "ChatGPT for Beginners", img: "img/course-6.jpg", rating: 3.55, learners: "3.5L+",
    level: "Beginner", duration: "4.5 Hrs", price: "Free", instructor: "Tom Anderson",
    description: "Learn to use ChatGPT effectively — prompt engineering, use cases, and AI-powered productivity.",
    skills: ["Prompt Engineering", "AI Use Cases", "Content Creation", "Productivity"],
    topics: [
      { title: "Introduction to AI & ChatGPT", notes: "ChatGPT is an AI language model developed by OpenAI.\n\n**What it can do:**\n- Answer questions and explain concepts\n- Write code, essays, emails\n- Summarize documents\n- Translate languages\n- Brainstorm ideas\n\n**How it works:**\n- Trained on massive text datasets\n- Uses transformer architecture\n- Generates text token by token\n- Does NOT browse the internet in real-time (unless enabled)",
        video: "https://www.youtube.com/watch?v=JTxsNm9IdYU", quiz: [
          { q: "Who developed ChatGPT?", opts: ["Google","OpenAI","Microsoft","Meta"], ans: 1 },
          { q: "ChatGPT is based on what architecture?", opts: ["CNN","RNN","Transformer","GAN"], ans: 2 }
      ]},
      { title: "Prompt Engineering", notes: "The quality of ChatGPT's output depends on your prompt.\n\n**Tips for better prompts:**\n1. Be specific and clear\n2. Provide context\n3. Set the role: 'You are a Python expert...'\n4. Specify format: 'Give me a bullet list'\n5. Use examples (few-shot prompting)\n6. Break complex tasks into steps\n\n**Example:**\nBad: 'Tell me about Python'\nGood: 'Explain Python list comprehensions with 3 examples, suitable for a beginner'",
        video: "https://www.youtube.com/watch?v=_ZvnD1Bs1Ls", quiz: [
          { q: "What improves ChatGPT output quality?", opts: ["Shorter prompts","Specific prompts","Random prompts","Vague prompts"], ans: 1 },
          { q: "Few-shot prompting means?", opts: ["Asking once","Providing examples","Using fewer words","Asking quickly"], ans: 1 }
      ]},
      { title: "Practical Use Cases", notes: "ChatGPT can boost productivity across many domains.\n\n**Coding:** Debug code, explain algorithms, generate boilerplate\n**Writing:** Draft emails, blog posts, social media content\n**Learning:** Explain concepts at your level, create study plans\n**Business:** Market research, SWOT analysis, meeting summaries\n**Creative:** Story writing, brainstorming, poetry\n\n**Limitations:**\n- Can hallucinate (generate false info)\n- Knowledge cutoff date\n- Not good at math\n- Cannot access real-time data",
        video: "https://www.youtube.com/watch?v=sTeoEFzVNSc", quiz: [
          { q: "What is a known ChatGPT limitation?", opts: ["Can't write code","Hallucination","Too slow","Only English"], ans: 1 },
          { q: "ChatGPT can help with?", opts: ["Only coding","Only writing","Multiple domains","Only math"], ans: 2 }
      ]}
    ]
  },
  "aws": {
    title: "AWS for Beginners", img: "img/course-7.jpg", rating: 4.53, learners: "1L+",
    level: "Beginner", duration: "3.0 Hrs", price: "Free", instructor: "James Wilson",
    description: "Introduction to Amazon Web Services — EC2, S3, Lambda, IAM and cloud computing fundamentals.",
    skills: ["Cloud Computing Basics", "EC2 & S3", "IAM Security", "Serverless"],
    topics: [
      { title: "Cloud Computing & AWS Overview", notes: "Cloud computing delivers computing services over the internet.\n\n**Service Models:**\n- IaaS (Infrastructure) — raw servers, storage\n- PaaS (Platform) — development platforms\n- SaaS (Software) — ready-to-use apps\n\n**AWS Regions & AZs:**\n- Regions: geographic areas (us-east-1, ap-south-1)\n- Availability Zones: data centers within regions\n- Edge Locations: for content delivery (CDN)",
        video: "https://www.youtube.com/watch?v=ulprqHHWlng", quiz: [
          { q: "IaaS stands for?", opts: ["Internet as a Service","Infrastructure as a Service","Integration as a Service","Information as a Service"], ans: 1 },
          { q: "AWS Regions are?", opts: ["Data centers","Geographic areas","Server racks","IP addresses"], ans: 1 }
      ]},
      { title: "EC2 & S3", notes: "**EC2 (Elastic Compute Cloud):**\n- Virtual servers in the cloud\n- Choose OS, CPU, RAM, storage\n- Instance types: t2.micro (free tier), m5.large, etc.\n- Pay per hour/second of usage\n\n**S3 (Simple Storage Service):**\n- Object storage for files\n- Buckets contain objects (files)\n- Virtually unlimited storage\n- Storage classes: Standard, IA, Glacier\n- Great for backups, static websites, data lakes",
        video: "https://www.youtube.com/watch?v=iHX-jtKIVNA", quiz: [
          { q: "EC2 provides?", opts: ["Storage","Virtual servers","DNS","Email"], ans: 1 },
          { q: "S3 stores data as?", opts: ["Tables","Blocks","Objects","Streams"], ans: 2 }
      ]},
      { title: "IAM & Security", notes: "**IAM (Identity & Access Management):**\n- Users: individual accounts\n- Groups: collections of users\n- Roles: temporary permissions for services\n- Policies: JSON documents defining permissions\n\n**Best Practices:**\n- Enable MFA (Multi-Factor Authentication)\n- Use least privilege principle\n- Never share root account credentials\n- Rotate access keys regularly\n- Use IAM roles for EC2 instances",
        video: "https://www.youtube.com/watch?v=iF9fs8Rdasc", quiz: [
          { q: "IAM Policies are written in?", opts: ["XML","YAML","JSON","CSV"], ans: 2 },
          { q: "MFA stands for?", opts: ["Multi-Factor Authentication","Multiple File Access","Main Function API","Managed Feature Account"], ans: 0 }
      ]}
    ]
  },
  "azure": {
    title: "Microsoft Azure Essentials", img: "img/course-8.jpg", rating: 4.64, learners: "4.4L+",
    level: "Intermediate", duration: "3.5 Hrs", price: "₹149", instructor: "Lisa Park",
    description: "Learn Microsoft Azure cloud services — VMs, App Services, Azure SQL, and DevOps fundamentals.",
    skills: ["Azure Portal", "Virtual Machines", "App Services", "Azure SQL"],
    topics: [
      { title: "Azure Fundamentals", notes: "Microsoft Azure is a cloud computing platform with 200+ services.\n\n**Core Services:**\n- Compute: Virtual Machines, App Services\n- Storage: Blob Storage, File Storage\n- Networking: Virtual Network, Load Balancer\n- Databases: Azure SQL, Cosmos DB\n\n**Key Concepts:**\n- Resource Groups organize related resources\n- Subscriptions manage billing\n- Azure Portal is the web-based management console\n- Azure CLI and PowerShell for automation",
        video: "https://www.youtube.com/watch?v=NKEFWlXQ2RE", quiz: [
          { q: "Azure is developed by?", opts: ["Amazon","Google","Microsoft","IBM"], ans: 2 },
          { q: "Resource Groups are for?", opts: ["Billing only","Organizing resources","User management","Security"], ans: 1 }
      ]},
      { title: "Virtual Machines & App Services", notes: "**Azure VMs:**\n- Full control over the OS\n- Choose Windows or Linux\n- Scale sets for auto-scaling\n- Pricing: pay-as-you-go or reserved\n\n**App Services:**\n- Fully managed platform for web apps\n- Supports .NET, Java, Node.js, Python, PHP\n- Built-in CI/CD, auto-scaling\n- No infrastructure management needed\n- Custom domains and SSL certificates",
        video: "https://www.youtube.com/watch?v=4BwyqmRTrx8", quiz: [
          { q: "App Services are?", opts: ["Self-managed","Fully managed","Free only","Windows only"], ans: 1 },
          { q: "Azure VMs support which OS?", opts: ["Windows only","Linux only","Both","Neither"], ans: 2 }
      ]}
    ]
  },
  "excel": {
    title: "Introduction to MS Excel", img: "img/course-9.jpg", rating: 4.6, learners: "4.2L+",
    level: "Beginner", duration: "3.5 Hrs", price: "Free", instructor: "Maria Garcia",
    description: "Master Excel basics — formulas, functions, charts, pivot tables and data analysis techniques.",
    skills: ["Formulas & Functions", "Charts", "Pivot Tables", "Data Analysis"],
    topics: [
      { title: "Excel Basics & Navigation", notes: "Microsoft Excel is a spreadsheet application for data organization and analysis.\n\n**Key Terms:**\n- Workbook: the Excel file\n- Worksheet/Sheet: individual tabs\n- Cell: intersection of row and column (e.g., A1, B5)\n- Range: group of cells (e.g., A1:C10)\n\n**Navigation Shortcuts:**\n- Ctrl+Home — go to cell A1\n- Ctrl+End — go to last used cell\n- Ctrl+Arrow — jump to edge of data\n- Ctrl+Page Up/Down — switch sheets",
        video: "https://www.youtube.com/watch?v=rwbho0CgEAE", quiz: [
          { q: "A cell is identified by?", opts: ["Row only","Column only","Row and column","Sheet name"], ans: 2 },
          { q: "An Excel file is called a?", opts: ["Worksheet","Workbook","Spreadsheet","Document"], ans: 1 }
      ]},
      { title: "Formulas & Functions", notes: "Formulas perform calculations on cell values.\n\n**Basic Operators:** +, -, *, /, ^ (power)\n\n**Essential Functions:**\n- `=SUM(A1:A10)` — add values\n- `=AVERAGE(A1:A10)` — mean value\n- `=COUNT(A1:A10)` — count numbers\n- `=MAX()`, `=MIN()` — largest/smallest\n- `=IF(condition, true, false)` — conditional\n- `=VLOOKUP(value, range, col, FALSE)` — lookup\n- `=CONCATENATE()` or `&` — join text",
        video: "https://www.youtube.com/watch?v=Jl0Qk63z2ZY", quiz: [
          { q: "Which function adds values?", opts: ["ADD","TOTAL","SUM","PLUS"], ans: 2 },
          { q: "VLOOKUP searches?", opts: ["Horizontally","Vertically","Diagonally","Randomly"], ans: 1 }
      ]},
      { title: "Charts & Pivot Tables", notes: "**Charts:**\n- Select data → Insert → Choose chart type\n- Types: Bar, Line, Pie, Scatter, Area\n- Customize: titles, legends, colors, labels\n\n**Pivot Tables:**\n- Summarize large datasets quickly\n- Select data → Insert → PivotTable\n- Drag fields to Rows, Columns, Values, Filters\n- Easily group, sort, and filter data\n- Create PivotCharts for visual summaries",
        video: "https://www.youtube.com/watch?v=qu-AK0Hv0b4", quiz: [
          { q: "Pivot Tables are used to?", opts: ["Format cells","Summarize data","Create macros","Print sheets"], ans: 1 },
          { q: "Which chart shows proportions?", opts: ["Bar","Line","Pie","Scatter"], ans: 2 }
      ]}
    ]
  },
  "statistics": {
    title: "Statistics For Data Science", img: "img/course-10.jpg", rating: 4.55, learners: "5.3L+",
    level: "Intermediate", duration: "2.5 Hrs", price: "₹299", instructor: "Dr. Priya Sharma",
    description: "Learn statistical concepts essential for data science — probability, distributions, hypothesis testing.",
    skills: ["Descriptive Statistics", "Probability", "Distributions", "Hypothesis Testing"],
    topics: [
      { title: "Descriptive Statistics", notes: "Descriptive statistics summarize and describe data.\n\n**Measures of Central Tendency:**\n- Mean: average of all values\n- Median: middle value when sorted\n- Mode: most frequent value\n\n**Measures of Spread:**\n- Range: max - min\n- Variance: average squared deviation\n- Standard Deviation: square root of variance\n- IQR: Q3 - Q1 (interquartile range)",
        video: "https://www.youtube.com/watch?v=SzZ6GpcfoQY", quiz: [
          { q: "The middle value in sorted data is?", opts: ["Mean","Median","Mode","Range"], ans: 1 },
          { q: "Standard deviation measures?", opts: ["Central tendency","Spread","Frequency","Correlation"], ans: 1 }
      ]},
      { title: "Probability Basics", notes: "Probability measures how likely an event is to occur.\n\n**Key Concepts:**\n- P(A) = favorable outcomes / total outcomes\n- Range: 0 (impossible) to 1 (certain)\n- Complement: P(not A) = 1 - P(A)\n\n**Rules:**\n- Addition: P(A or B) = P(A) + P(B) - P(A and B)\n- Multiplication: P(A and B) = P(A) × P(B|A)\n- Independent events: P(A and B) = P(A) × P(B)\n\n**Bayes' Theorem:**\nP(A|B) = P(B|A) × P(A) / P(B)",
        video: "https://www.youtube.com/watch?v=uzkc-qNVoOk", quiz: [
          { q: "Probability of an impossible event?", opts: ["1","0","0.5","-1"], ans: 1 },
          { q: "P(not A) equals?", opts: ["P(A)","1 - P(A)","1 + P(A)","P(A) × 2"], ans: 1 }
      ]}
    ]
  },
  "java": {
    title: "Java Programming", img: "img/course-11.jpg", rating: 4.45, learners: "5L+",
    level: "Beginner", duration: "2.0 Hrs", price: "Free", instructor: "Kevin Zhang",
    description: "Learn Java fundamentals — OOP concepts, classes, inheritance, and exception handling.",
    skills: ["Java Syntax", "OOP Concepts", "Inheritance", "Exception Handling"],
    topics: [
      { title: "Java Basics", notes: "Java is a platform-independent, object-oriented programming language.\n\n**Hello World:**\n```java\npublic class Main {\n    public static void main(String[] args) {\n        System.out.println(\"Hello, World!\");\n    }\n}\n```\n\n**Data Types:** int, double, boolean, char, String\n**Variables:** `int age = 21;`\n**Input:** `Scanner sc = new Scanner(System.in);`\n**Compilation:** `javac Main.java` → `java Main`",
        video: "https://www.youtube.com/watch?v=eIrMbAQSU34", quiz: [
          { q: "Java is what type of language?", opts: ["Procedural","Object-Oriented","Functional","Scripting"], ans: 1 },
          { q: "Which prints output in Java?", opts: ["print()","echo","System.out.println()","console.log()"], ans: 2 }
      ]},
      { title: "OOP — Classes & Objects", notes: "Java is built around Object-Oriented Programming.\n\n**Class:** blueprint for objects\n**Object:** instance of a class\n\n```java\npublic class Student {\n    String name;\n    int age;\n\n    public Student(String name, int age) {\n        this.name = name;\n        this.age = age;\n    }\n\n    public void greet() {\n        System.out.println(\"Hi, I'm \" + name);\n    }\n}\n\nStudent s = new Student(\"Utkarsh\", 21);\ns.greet();\n```\n\n**Four Pillars of OOP:**\n1. Encapsulation\n2. Abstraction\n3. Inheritance\n4. Polymorphism",
        video: "https://www.youtube.com/watch?v=IUqKuGNasdM", quiz: [
          { q: "A class is a?", opts: ["Variable","Blueprint","Function","Loop"], ans: 1 },
          { q: "How many pillars of OOP?", opts: ["2","3","4","5"], ans: 2 }
      ]},
      { title: "Inheritance & Polymorphism", notes: "**Inheritance:** A class inherits fields/methods from another class.\n\n```java\npublic class Animal {\n    void speak() { System.out.println(\"...\"); }\n}\npublic class Dog extends Animal {\n    void speak() { System.out.println(\"Woof!\"); }\n}\n```\n\n**Polymorphism:** Same method behaves differently.\n- Compile-time: method overloading (same name, different params)\n- Runtime: method overriding (subclass redefines parent method)\n\n**Keywords:** `extends`, `super`, `@Override`, `abstract`, `interface`",
        video: "https://www.youtube.com/watch?v=Zs342ePFvRI", quiz: [
          { q: "Which keyword enables inheritance?", opts: ["inherits","implements","extends","super"], ans: 2 },
          { q: "Method overriding is which type of polymorphism?", opts: ["Compile-time","Runtime","Static","None"], ans: 1 }
      ]}
    ]
  },
  "c": {
    title: "C for Beginners", img: "img/course-12.png", rating: 4.5, learners: "1.1L+",
    level: "Beginner", duration: "1.5 Hrs", price: "Free", instructor: "Prof. David Lee",
    description: "Learn C programming from scratch — variables, loops, arrays, pointers and file handling.",
    skills: ["C Syntax", "Pointers", "Arrays", "File I/O"],
    topics: [
      { title: "C Basics & Syntax", notes: "C is a powerful, low-level programming language.\n\n**Hello World:**\n```c\n#include <stdio.h>\nint main() {\n    printf(\"Hello, World!\\n\");\n    return 0;\n}\n```\n\n**Data Types:** int, float, double, char\n**Variables:** `int age = 21;`\n**Input/Output:** `scanf()` and `printf()`\n**Compilation:** `gcc program.c -o program`",
        video: "https://www.youtube.com/watch?v=KJgsSFOSQv0", quiz: [
          { q: "Which header is needed for printf?", opts: ["stdlib.h","string.h","stdio.h","math.h"], ans: 2 },
          { q: "C programs start from which function?", opts: ["start()","begin()","main()","run()"], ans: 2 }
      ]},
      { title: "Arrays & Pointers", notes: "**Arrays:** Collections of same-type elements.\n```c\nint marks[5] = {90, 85, 78, 92, 88};\nprintf(\"%d\", marks[0]); // 90\n```\n\n**Pointers:** Variables that store memory addresses.\n```c\nint x = 10;\nint *ptr = &x;  // ptr holds address of x\nprintf(\"%d\", *ptr); // 10 (dereferencing)\n```\n\n**Key Concepts:**\n- `&` — address-of operator\n- `*` — dereference operator\n- Arrays and pointers are closely related\n- `arr[i]` is equivalent to `*(arr + i)`",
        video: "https://www.youtube.com/watch?v=zuegQmMdy8M", quiz: [
          { q: "& operator returns?", opts: ["Value","Address","Size","Type"], ans: 1 },
          { q: "Array index starts at?", opts: ["1","0","-1","Any number"], ans: 1 }
      ]},
      { title: "Functions & File I/O", notes: "**Functions:**\n```c\nint add(int a, int b) {\n    return a + b;\n}\nint result = add(5, 3); // 8\n```\n\n**File I/O:**\n```c\nFILE *fp = fopen(\"data.txt\", \"w\");\nfprintf(fp, \"Hello File!\");\nfclose(fp);\n\nfp = fopen(\"data.txt\", \"r\");\nchar buffer[100];\nfgets(buffer, 100, fp);\nprintf(\"%s\", buffer);\nfclose(fp);\n```\n\n**File Modes:** \"r\" (read), \"w\" (write), \"a\" (append), \"r+\" (read+write)",
        video: "https://www.youtube.com/watch?v=Bz4MxDeEM6k", quiz: [
          { q: "Which function opens a file in C?", opts: ["open()","fopen()","file_open()","read()"], ans: 1 },
          { q: "\"w\" mode does what?", opts: ["Read","Write (overwrite)","Append","Execute"], ans: 1 }
      ]}
    ]
  }
};
