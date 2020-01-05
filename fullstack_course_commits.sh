#!/bin/bash

# Full-Stack Development Course Commits Generator
# Creates a realistic learning journey through 2020

# Initialize git repo if not already initialized
if [ ! -d ".git" ]; then
    echo "Initializing git repository..."
    git init
fi

# Create directory structure
mkdir -p html-css javascript nodejs react databases backend projects

# Function to generate random time
random_time() {
    printf "%02d:%02d:%02d" $((10 + RANDOM % 12)) $((RANDOM % 60)) $((RANDOM % 60))
}

# Function to create a commit
create_commit() {
    local date=$1
    local time=$2
    local message=$3
    local files=("${@:4}")

    local datetime="${date} ${time}"

    # Create/modify files
    for file in "${files[@]}"; do
        if [ ! -f "$file" ]; then
            mkdir -p "$(dirname "$file")"
            echo "// Created on ${date}" > "$file"
        else
            echo "// Updated on ${date}" >> "$file"
        fi
        git add "$file"
    done

    # Create commit with the specified date
    GIT_AUTHOR_DATE="${datetime}" GIT_COMMITTER_DATE="${datetime}" \
        git commit -m "$message" --quiet
}

# Course curriculum with dates, commit messages, and files
declare -a COMMITS=(
    # January 2020 - HTML Basics
    "2020-01-05|Start learning web development - HTML basics|html-css/index.html"
    "2020-01-05|Add basic HTML structure and headings|html-css/index.html"
    "2020-01-06|Learn HTML paragraphs and text formatting|html-css/text.html"
    "2020-01-06|Practice HTML lists - ordered and unordered|html-css/lists.html"
    "2020-01-07|Create HTML links and navigation|html-css/links.html"
    "2020-01-07|Add images to HTML pages|html-css/images.html"
    "2020-01-08|Learn HTML tables for data display|html-css/tables.html"
    "2020-01-09|Practice HTML forms - input fields|html-css/forms.html"
    "2020-01-09|Add form validation attributes|html-css/forms.html"
    "2020-01-10|Learn semantic HTML elements|html-css/semantic.html"
    "2020-01-11|Create HTML5 page structure with header, nav, footer|html-css/semantic.html"
    "2020-01-12|Build first complete HTML page|html-css/first-page.html"

    # Late January - CSS Basics
    "2020-01-15|Start learning CSS - selectors and properties|html-css/style.css"
    "2020-01-15|Apply CSS colors and backgrounds|html-css/style.css"
    "2020-01-16|Learn CSS box model - margin, padding, border|html-css/box-model.css"
    "2020-01-16|Practice CSS typography and fonts|html-css/typography.css"
    "2020-01-17|Add CSS text styling and alignment|html-css/typography.css"
    "2020-01-18|Learn CSS display and positioning|html-css/layout.css"
    "2020-01-19|Practice CSS flexbox layout|html-css/flexbox.css"
    "2020-01-19|Create responsive navigation with flexbox|html-css/flexbox.css"
    "2020-01-20|Learn CSS Grid layout basics|html-css/grid.css"
    "2020-01-21|Build page layout with CSS Grid|html-css/grid.css"
    "2020-01-22|Add CSS transitions and animations|html-css/animations.css"
    "2020-01-23|Learn CSS media queries for responsive design|html-css/responsive.css"
    "2020-01-24|Create mobile-first responsive layout|html-css/responsive.css"
    "2020-01-25|Build portfolio website with HTML/CSS|projects/portfolio/index.html"
    "2020-01-26|Style portfolio website|projects/portfolio/style.css"
    "2020-01-27|Add responsive design to portfolio|projects/portfolio/style.css"

    # February 2020 - JavaScript Basics
    "2020-02-01|Start learning JavaScript - variables and data types|javascript/basics.js"
    "2020-02-01|Practice JavaScript operators|javascript/operators.js"
    "2020-02-02|Learn JavaScript conditionals - if/else|javascript/conditionals.js"
    "2020-02-02|Practice switch statements|javascript/conditionals.js"
    "2020-02-03|Learn JavaScript loops - for and while|javascript/loops.js"
    "2020-02-03|Practice array iteration|javascript/loops.js"
    "2020-02-04|Learn JavaScript functions|javascript/functions.js"
    "2020-02-04|Practice arrow functions|javascript/functions.js"
    "2020-02-05|Learn JavaScript arrays and methods|javascript/arrays.js"
    "2020-02-05|Practice array manipulation - map, filter, reduce|javascript/arrays.js"
    "2020-02-06|Learn JavaScript objects|javascript/objects.js"
    "2020-02-07|Practice object methods and this keyword|javascript/objects.js"
    "2020-02-08|Learn DOM manipulation|javascript/dom.js"
    "2020-02-08|Practice selecting and modifying elements|javascript/dom.js"
    "2020-02-09|Add event listeners to elements|javascript/events.js"
    "2020-02-10|Create interactive button with JavaScript|javascript/events.js"
    "2020-02-11|Learn JavaScript ES6 features|javascript/es6.js"
    "2020-02-11|Practice destructuring and spread operator|javascript/es6.js"
    "2020-02-12|Learn template literals|javascript/es6.js"
    "2020-02-13|Practice JavaScript async programming basics|javascript/async-basics.js"
    "2020-02-14|Learn setTimeout and setInterval|javascript/timers.js"
    "2020-02-15|Build calculator with JavaScript|projects/calculator/script.js"
    "2020-02-16|Add calculator styling|projects/calculator/style.css"
    "2020-02-17|Build todo list app|projects/todo/script.js"
    "2020-02-18|Add todo list styling and localStorage|projects/todo/script.js"
    "2020-02-19|Create interactive quiz app|projects/quiz/script.js"

    # March 2020 - Advanced JavaScript
    "2020-03-01|Learn JavaScript classes and OOP|javascript/oop.js"
    "2020-03-01|Practice creating classes|javascript/oop.js"
    "2020-03-02|Learn JavaScript inheritance|javascript/inheritance.js"
    "2020-03-03|Practice prototypes and prototype chain|javascript/prototypes.js"
    "2020-03-04|Learn JavaScript closures|javascript/closures.js"
    "2020-03-05|Learn JavaScript promises|javascript/promises.js"
    "2020-03-05|Practice promise chaining|javascript/promises.js"
    "2020-03-06|Learn async/await syntax|javascript/async-await.js"
    "2020-03-07|Practice error handling with try/catch|javascript/error-handling.js"
    "2020-03-08|Learn JavaScript modules - import/export|javascript/modules.js"
    "2020-03-09|Learn Fetch API for HTTP requests|javascript/fetch.js"
    "2020-03-10|Practice working with JSON data|javascript/json.js"
    "2020-03-11|Build weather app with API|projects/weather-app/script.js"
    "2020-03-12|Add weather app styling|projects/weather-app/style.css"
    "2020-03-13|Improve weather app error handling|projects/weather-app/script.js"
    "2020-03-15|Learn local storage and session storage|javascript/storage.js"
    "2020-03-16|Build note-taking app with localStorage|projects/notes-app/script.js"
    "2020-03-18|Learn JavaScript design patterns|javascript/design-patterns.js"
    "2020-03-20|Practice module pattern|javascript/design-patterns.js"

    # April 2020 - React Basics
    "2020-04-01|Start learning React - setup and basics|react/README.md"
    "2020-04-01|Create first React component|react/FirstComponent.jsx"
    "2020-04-02|Learn JSX syntax|react/JSX-examples.jsx"
    "2020-04-02|Practice React props|react/Props.jsx"
    "2020-04-03|Learn React state with useState|react/State.jsx"
    "2020-04-04|Practice state management|react/StateManagement.jsx"
    "2020-04-05|Learn React event handling|react/Events.jsx"
    "2020-04-06|Practice conditional rendering|react/ConditionalRendering.jsx"
    "2020-04-07|Learn React lists and keys|react/Lists.jsx"
    "2020-04-08|Practice rendering dynamic lists|react/Lists.jsx"
    "2020-04-09|Learn React forms and controlled components|react/Forms.jsx"
    "2020-04-10|Build login form with React|react/LoginForm.jsx"
    "2020-04-11|Learn React useEffect hook|react/UseEffect.jsx"
    "2020-04-12|Practice side effects and cleanup|react/UseEffect.jsx"
    "2020-04-13|Learn component lifecycle|react/Lifecycle.jsx"
    "2020-04-14|Build counter app with React|projects/react-counter/Counter.jsx"
    "2020-04-15|Create todo app with React|projects/react-todo/TodoApp.jsx"
    "2020-04-16|Add todo filtering functionality|projects/react-todo/TodoApp.jsx"
    "2020-04-17|Style React todo app|projects/react-todo/styles.css"
    "2020-04-18|Learn React context API|react/Context.jsx"
    "2020-04-19|Practice global state with context|react/Context.jsx"
    "2020-04-20|Learn React custom hooks|react/CustomHooks.jsx"
    "2020-04-21|Create reusable custom hooks|react/CustomHooks.jsx"
    "2020-04-22|Build React weather dashboard|projects/react-weather/WeatherDashboard.jsx"
    "2020-04-23|Add API integration to weather dashboard|projects/react-weather/WeatherDashboard.jsx"
    "2020-04-25|Learn React Router basics|react/Router.jsx"
    "2020-04-26|Practice navigation and routing|react/Router.jsx"
    "2020-04-28|Build multi-page React app|projects/react-blog/App.jsx"
    "2020-04-29|Add routing to React blog|projects/react-blog/App.jsx"
    "2020-04-30|Style React blog application|projects/react-blog/styles.css"

    # May 2020 - Node.js and Backend
    "2020-05-01|Start learning Node.js - basics and modules|nodejs/basics.js"
    "2020-05-02|Learn Node.js file system module|nodejs/filesystem.js"
    "2020-05-03|Practice reading and writing files|nodejs/filesystem.js"
    "2020-05-04|Learn Node.js HTTP module|nodejs/http-server.js"
    "2020-05-05|Create basic HTTP server|nodejs/http-server.js"
    "2020-05-06|Learn Express.js framework|backend/express-intro.js"
    "2020-05-07|Setup Express server|backend/server.js"
    "2020-05-08|Learn Express routing|backend/routes.js"
    "2020-05-09|Create REST API endpoints|backend/api.js"
    "2020-05-10|Practice GET and POST requests|backend/api.js"
    "2020-05-11|Learn Express middleware|backend/middleware.js"
    "2020-05-12|Add error handling middleware|backend/middleware.js"
    "2020-05-13|Learn request validation|backend/validation.js"
    "2020-05-14|Add body parsing and CORS|backend/server.js"
    "2020-05-15|Learn environment variables with dotenv|backend/.env.example"
    "2020-05-16|Setup project structure for API|backend/app.js"
    "2020-05-18|Build user registration endpoint|backend/routes/auth.js"
    "2020-05-19|Add user login functionality|backend/routes/auth.js"
    "2020-05-20|Learn JWT authentication|backend/auth/jwt.js"
    "2020-05-21|Implement JWT token generation|backend/auth/jwt.js"
    "2020-05-22|Add authentication middleware|backend/middleware/auth.js"
    "2020-05-23|Create protected routes|backend/routes/protected.js"
    "2020-05-25|Learn password hashing with bcrypt|backend/auth/password.js"
    "2020-05-26|Implement secure password storage|backend/auth/password.js"

    # June 2020 - Databases
    "2020-06-01|Start learning databases - SQL basics|databases/sql-basics.sql"
    "2020-06-02|Practice SQL SELECT queries|databases/select.sql"
    "2020-06-03|Learn SQL WHERE and filtering|databases/where.sql"
    "2020-06-04|Practice SQL JOIN operations|databases/joins.sql"
    "2020-06-05|Learn SQL INSERT, UPDATE, DELETE|databases/crud.sql"
    "2020-06-06|Create database schema for blog|databases/schema.sql"
    "2020-06-08|Start learning MongoDB basics|databases/mongodb-intro.js"
    "2020-06-09|Learn MongoDB CRUD operations|databases/mongodb-crud.js"
    "2020-06-10|Practice MongoDB queries|databases/mongodb-queries.js"
    "2020-06-11|Learn Mongoose ODM|databases/mongoose-intro.js"
    "2020-06-12|Create Mongoose schemas|databases/models/User.js"
    "2020-06-13|Add user model with validation|databases/models/User.js"
    "2020-06-14|Create post model|databases/models/Post.js"
    "2020-06-15|Learn Mongoose relationships|databases/relationships.js"
    "2020-06-16|Practice model associations|databases/relationships.js"
    "2020-06-17|Connect Express to MongoDB|backend/config/database.js"
    "2020-06-18|Create user CRUD operations|backend/controllers/userController.js"
    "2020-06-19|Add post CRUD endpoints|backend/controllers/postController.js"
    "2020-06-20|Implement data validation|backend/validators/userValidator.js"
    "2020-06-22|Learn database indexing|databases/indexing.js"
    "2020-06-23|Optimize database queries|databases/optimization.js"
    "2020-06-25|Add pagination to API|backend/utils/pagination.js"
    "2020-06-26|Implement search functionality|backend/controllers/searchController.js"

    # July 2020 - Full-Stack Integration
    "2020-07-01|Start full-stack blog project|projects/fullstack-blog/README.md"
    "2020-07-02|Setup backend structure|projects/fullstack-blog/backend/server.js"
    "2020-07-03|Create database models|projects/fullstack-blog/backend/models/User.js"
    "2020-07-04|Add authentication routes|projects/fullstack-blog/backend/routes/auth.js"
    "2020-07-05|Implement user registration|projects/fullstack-blog/backend/controllers/authController.js"
    "2020-07-06|Add login functionality|projects/fullstack-blog/backend/controllers/authController.js"
    "2020-07-07|Create post routes|projects/fullstack-blog/backend/routes/posts.js"
    "2020-07-08|Implement post CRUD operations|projects/fullstack-blog/backend/controllers/postController.js"
    "2020-07-09|Add comment functionality|projects/fullstack-blog/backend/models/Comment.js"
    "2020-07-10|Setup React frontend|projects/fullstack-blog/frontend/src/App.jsx"
    "2020-07-11|Create authentication context|projects/fullstack-blog/frontend/src/context/AuthContext.jsx"
    "2020-07-12|Build login component|projects/fullstack-blog/frontend/src/components/Login.jsx"
    "2020-07-13|Build registration component|projects/fullstack-blog/frontend/src/components/Register.jsx"
    "2020-07-14|Create post list component|projects/fullstack-blog/frontend/src/components/PostList.jsx"
    "2020-07-15|Build post detail component|projects/fullstack-blog/frontend/src/components/PostDetail.jsx"
    "2020-07-16|Add create post form|projects/fullstack-blog/frontend/src/components/CreatePost.jsx"
    "2020-07-17|Implement API service layer|projects/fullstack-blog/frontend/src/services/api.js"
    "2020-07-18|Connect frontend to backend API|projects/fullstack-blog/frontend/src/services/api.js"
    "2020-07-20|Add error handling to frontend|projects/fullstack-blog/frontend/src/utils/errorHandler.js"
    "2020-07-21|Implement loading states|projects/fullstack-blog/frontend/src/components/Loading.jsx"
    "2020-07-22|Style blog application|projects/fullstack-blog/frontend/src/styles/main.css"
    "2020-07-23|Add responsive design|projects/fullstack-blog/frontend/src/styles/responsive.css"
    "2020-07-24|Implement comment section|projects/fullstack-blog/frontend/src/components/Comments.jsx"
    "2020-07-25|Add user profile page|projects/fullstack-blog/frontend/src/components/Profile.jsx"
    "2020-07-27|Implement edit post functionality|projects/fullstack-blog/frontend/src/components/EditPost.jsx"
    "2020-07-28|Add delete post feature|projects/fullstack-blog/frontend/src/components/PostActions.jsx"
    "2020-07-29|Implement search feature|projects/fullstack-blog/frontend/src/components/Search.jsx"
    "2020-07-30|Add pagination to posts|projects/fullstack-blog/frontend/src/components/Pagination.jsx"

    # August 2020 - Advanced Topics
    "2020-08-01|Learn Redux state management|react/redux/intro.js"
    "2020-08-02|Setup Redux store|react/redux/store.js"
    "2020-08-03|Create Redux actions|react/redux/actions.js"
    "2020-08-04|Implement Redux reducers|react/redux/reducers.js"
    "2020-08-05|Connect React to Redux|react/redux/connect.jsx"
    "2020-08-06|Learn Redux Toolkit|react/redux/toolkit.js"
    "2020-08-08|Refactor blog with Redux|projects/fullstack-blog/frontend/src/store/store.js"
    "2020-08-09|Add Redux slices|projects/fullstack-blog/frontend/src/store/slices/authSlice.js"
    "2020-08-10|Implement async thunks|projects/fullstack-blog/frontend/src/store/slices/postSlice.js"
    "2020-08-12|Learn WebSocket basics|nodejs/websocket-intro.js"
    "2020-08-13|Implement Socket.io|backend/socket.js"
    "2020-08-14|Add real-time chat feature|projects/chat-app/server.js"
    "2020-08-15|Build chat frontend|projects/chat-app/client/Chat.jsx"
    "2020-08-17|Learn file upload handling|backend/upload.js"
    "2020-08-18|Implement image upload|backend/routes/upload.js"
    "2020-08-19|Add profile picture upload|projects/fullstack-blog/backend/routes/profile.js"
    "2020-08-20|Learn email sending with Nodemailer|backend/email/mailer.js"
    "2020-08-21|Implement password reset email|backend/email/passwordReset.js"
    "2020-08-23|Add email verification|backend/routes/verify.js"
    "2020-08-25|Learn API rate limiting|backend/middleware/rateLimit.js"
    "2020-08-26|Add security headers with Helmet|backend/middleware/security.js"
    "2020-08-27|Implement input sanitization|backend/middleware/sanitize.js"
    "2020-08-28|Learn OAuth 2.0 basics|backend/auth/oauth.js"
    "2020-08-30|Add Google OAuth login|backend/auth/googleOAuth.js"

    # September 2020 - Testing and Deployment
    "2020-09-01|Learn unit testing with Jest|javascript/testing/intro.test.js"
    "2020-09-02|Write first unit tests|javascript/testing/functions.test.js"
    "2020-09-03|Learn React testing library|react/testing/component.test.jsx"
    "2020-09-04|Write component tests|react/testing/TodoList.test.jsx"
    "2020-09-05|Learn integration testing|backend/tests/integration.test.js"
    "2020-09-07|Write API endpoint tests|backend/tests/api.test.js"
    "2020-09-08|Add test coverage|backend/tests/coverage.test.js"
    "2020-09-09|Learn E2E testing basics|testing/e2e-intro.js"
    "2020-09-10|Setup Cypress for E2E testing|testing/cypress.config.js"
    "2020-09-12|Write E2E tests|testing/e2e/blog.spec.js"
    "2020-09-14|Learn Git and version control|git/basics.md"
    "2020-09-15|Practice Git branching|git/branching.md"
    "2020-09-16|Learn deployment basics|deployment/intro.md"
    "2020-09-17|Setup production environment|deployment/production.config.js"
    "2020-09-18|Learn Docker basics|deployment/Dockerfile"
    "2020-09-19|Create Docker containers|deployment/docker-compose.yml"
    "2020-09-21|Learn CI/CD basics|deployment/ci-cd.yml"
    "2020-09-22|Setup GitHub Actions|.github/workflows/main.yml"
    "2020-09-23|Deploy backend to Heroku|deployment/heroku.md"
    "2020-09-24|Deploy frontend to Netlify|deployment/netlify.md"
    "2020-09-25|Configure environment variables|deployment/env-config.md"
    "2020-09-27|Setup MongoDB Atlas|deployment/mongodb-atlas.md"
    "2020-09-28|Add production database|deployment/database-config.js"
    "2020-09-29|Configure CORS for production|backend/config/cors.js"
    "2020-09-30|Test production deployment|deployment/testing.md"

    # October 2020 - Advanced Projects
    "2020-10-01|Start e-commerce project|projects/ecommerce/README.md"
    "2020-10-02|Setup e-commerce backend|projects/ecommerce/backend/server.js"
    "2020-10-03|Create product model|projects/ecommerce/backend/models/Product.js"
    "2020-10-04|Add product CRUD operations|projects/ecommerce/backend/controllers/productController.js"
    "2020-10-05|Create cart model|projects/ecommerce/backend/models/Cart.js"
    "2020-10-06|Implement cart functionality|projects/ecommerce/backend/controllers/cartController.js"
    "2020-10-07|Create order model|projects/ecommerce/backend/models/Order.js"
    "2020-10-08|Add order processing|projects/ecommerce/backend/controllers/orderController.js"
    "2020-10-09|Setup React frontend for e-commerce|projects/ecommerce/frontend/src/App.jsx"
    "2020-10-10|Build product listing page|projects/ecommerce/frontend/src/pages/Products.jsx"
    "2020-10-12|Create product detail page|projects/ecommerce/frontend/src/pages/ProductDetail.jsx"
    "2020-10-13|Build shopping cart component|projects/ecommerce/frontend/src/components/Cart.jsx"
    "2020-10-14|Implement cart functionality|projects/ecommerce/frontend/src/components/Cart.jsx"
    "2020-10-15|Create checkout page|projects/ecommerce/frontend/src/pages/Checkout.jsx"
    "2020-10-16|Add payment integration basics|projects/ecommerce/backend/payment/stripe.js"
    "2020-10-17|Implement Stripe payment|projects/ecommerce/backend/routes/payment.js"
    "2020-10-19|Add order confirmation|projects/ecommerce/frontend/src/pages/OrderConfirmation.jsx"
    "2020-10-20|Build admin dashboard|projects/ecommerce/frontend/src/pages/Admin.jsx"
    "2020-10-21|Add product management for admin|projects/ecommerce/frontend/src/components/ProductManagement.jsx"
    "2020-10-22|Implement order management|projects/ecommerce/frontend/src/components/OrderManagement.jsx"
    "2020-10-23|Add user reviews and ratings|projects/ecommerce/backend/models/Review.js"
    "2020-10-24|Implement review functionality|projects/ecommerce/frontend/src/components/Reviews.jsx"
    "2020-10-26|Add product filtering|projects/ecommerce/frontend/src/components/ProductFilter.jsx"
    "2020-10-27|Implement product search|projects/ecommerce/frontend/src/components/Search.jsx"
    "2020-10-28|Add image gallery for products|projects/ecommerce/frontend/src/components/ImageGallery.jsx"
    "2020-10-29|Style e-commerce application|projects/ecommerce/frontend/src/styles/main.css"
    "2020-10-30|Optimize performance|projects/ecommerce/frontend/src/utils/optimization.js"

    # November 2020 - TypeScript and Modern Tools
    "2020-11-01|Start learning TypeScript|typescript/basics.ts"
    "2020-11-02|Learn TypeScript types|typescript/types.ts"
    "2020-11-03|Practice TypeScript interfaces|typescript/interfaces.ts"
    "2020-11-04|Learn TypeScript classes|typescript/classes.ts"
    "2020-11-05|Practice TypeScript generics|typescript/generics.ts"
    "2020-11-06|Convert React app to TypeScript|react/typescript/App.tsx"
    "2020-11-07|Add TypeScript to backend|backend/typescript/server.ts"
    "2020-11-09|Learn Next.js basics|nextjs/intro.tsx"
    "2020-11-10|Create Next.js pages|nextjs/pages/index.tsx"
    "2020-11-11|Learn Next.js routing|nextjs/pages/about.tsx"
    "2020-11-12|Implement SSR with Next.js|nextjs/pages/posts.tsx"
    "2020-11-13|Add API routes in Next.js|nextjs/pages/api/users.ts"
    "2020-11-14|Learn static generation|nextjs/static/blog.tsx"
    "2020-11-16|Start GraphQL learning|graphql/intro.md"
    "2020-11-17|Learn GraphQL schema|graphql/schema.graphql"
    "2020-11-18|Create GraphQL resolvers|graphql/resolvers.js"
    "2020-11-19|Setup Apollo Server|graphql/apollo-server.js"
    "2020-11-20|Build GraphQL queries|graphql/queries.js"
    "2020-11-21|Implement GraphQL mutations|graphql/mutations.js"
    "2020-11-23|Add Apollo Client to React|react/graphql/apollo-client.jsx"
    "2020-11-24|Fetch data with GraphQL|react/graphql/queries.jsx"
    "2020-11-25|Learn Webpack basics|webpack/webpack.config.js"
    "2020-11-26|Configure Webpack loaders|webpack/loaders.config.js"
    "2020-11-27|Add Webpack plugins|webpack/plugins.config.js"
    "2020-11-28|Optimize build with Webpack|webpack/optimization.config.js"
    "2020-11-30|Learn Babel configuration|babel/babel.config.js"

    # December 2020 - Final Projects and Polish
    "2020-12-01|Start social media project|projects/social-media/README.md"
    "2020-12-02|Setup social media backend|projects/social-media/backend/server.js"
    "2020-12-03|Create user profile model|projects/social-media/backend/models/Profile.js"
    "2020-12-04|Add post model with likes|projects/social-media/backend/models/Post.js"
    "2020-12-05|Implement follow/unfollow|projects/social-media/backend/controllers/followController.js"
    "2020-12-06|Create news feed algorithm|projects/social-media/backend/utils/newsFeed.js"
    "2020-12-07|Add notification system|projects/social-media/backend/models/Notification.js"
    "2020-12-08|Implement real-time notifications|projects/social-media/backend/socket/notifications.js"
    "2020-12-09|Build frontend feed component|projects/social-media/frontend/src/components/Feed.jsx"
    "2020-12-10|Create post composer|projects/social-media/frontend/src/components/PostComposer.jsx"
    "2020-12-11|Add like and comment features|projects/social-media/frontend/src/components/PostActions.jsx"
    "2020-12-12|Build user profile page|projects/social-media/frontend/src/pages/Profile.jsx"
    "2020-12-14|Implement friend suggestions|projects/social-media/frontend/src/components/Suggestions.jsx"
    "2020-12-15|Add messaging feature|projects/social-media/backend/models/Message.js"
    "2020-12-16|Build chat interface|projects/social-media/frontend/src/components/Messenger.jsx"
    "2020-12-17|Add image uploads to posts|projects/social-media/backend/routes/media.js"
    "2020-12-18|Implement hashtag functionality|projects/social-media/backend/utils/hashtags.js"
    "2020-12-19|Add explore page|projects/social-media/frontend/src/pages/Explore.jsx"
    "2020-12-21|Optimize database queries|projects/social-media/backend/optimization/queries.js"
    "2020-12-22|Add caching with Redis|projects/social-media/backend/cache/redis.js"
    "2020-12-23|Implement lazy loading|projects/social-media/frontend/src/utils/lazyLoad.js"
    "2020-12-24|Add PWA features|projects/social-media/frontend/public/manifest.json"
    "2020-12-26|Write comprehensive tests|projects/social-media/tests/integration.test.js"
    "2020-12-27|Setup production deployment|projects/social-media/deployment/production.yml"
    "2020-12-28|Add monitoring and logging|projects/social-media/backend/monitoring/logger.js"
    "2020-12-29|Optimize frontend bundle|projects/social-media/frontend/webpack.prod.js"
    "2020-12-30|Final bug fixes and polish|projects/social-media/CHANGELOG.md"
    "2020-12-31|Complete full-stack developer journey 2020|LEARNING-JOURNEY.md"
)

echo "=========================================="
echo "Full-Stack Development Course 2020"
echo "=========================================="
echo ""
echo "Creating commits for a complete learning journey..."
echo "This will create ${#COMMITS[@]} commits throughout 2020"
echo ""

commit_count=0
current_date=""
commits_today=0

for commit_line in "${COMMITS[@]}"; do
    IFS='|' read -r date message files <<< "$commit_line"

    # Check if we're on a new date
    if [ "$date" != "$current_date" ]; then
        current_date="$date"
        commits_today=0
    fi

    # Generate random time (spread throughout the day)
    time=$(random_time)

    # Convert files string to array
    IFS=' ' read -ra file_array <<< "$files"

    # Create the commit
    create_commit "$date" "$time" "$message" "${file_array[@]}"

    ((commit_count++))
    ((commits_today++))

    # Progress indicator
    if [ $((commit_count % 20)) -eq 0 ]; then
        echo "  Created $commit_count commits..."
    fi
done

echo ""
echo "=========================================="
echo "✓ Successfully created $commit_count commits!"
echo "=========================================="
echo ""
echo "Course Coverage:"
echo "  - HTML & CSS (January)"
echo "  - JavaScript Basics (February)"
echo "  - Advanced JavaScript (March)"
echo "  - React (April)"
echo "  - Node.js & Backend (May)"
echo "  - Databases (June)"
echo "  - Full-Stack Integration (July)"
echo "  - Advanced Topics (August)"
echo "  - Testing & Deployment (September)"
echo "  - Advanced Projects (October)"
echo "  - TypeScript & Modern Tools (November)"
echo "  - Final Projects (December)"
echo ""
echo "Next steps:"
echo "  1. Review commits: git log --oneline --graph"
echo "  2. Create GitHub repository"
echo "  3. Add remote: git remote add origin <your-repo-url>"
echo "  4. Push: git push -u origin main"
echo ""
