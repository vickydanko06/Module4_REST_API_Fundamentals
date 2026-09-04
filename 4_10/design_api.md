API Design: Fitness Tracker
Version: V1
URL: https://api.fitnesstracker.com/v1

Authentication: JWT Bearer Token
Rate Limit: 100 requests per minute
________________________________________________________________________
**Resources:**
        1. Users - People who use the fitness tracker
        2. Plans - Plans that list the exercises associated with a workout plan
        3. Exercises - List of all exercises
        4. Trackers - allows users to track progress in a given exercise that is in a plan

**Endpoints:**
users
    POST /users <-creates a new user
    GET /users/{id} <-get user profile
    PUT /users/{id} <-update user profile
    DELETE /users/{id} <-delete a user profile
    
plans
    POST /plans <-creates a new plan
    POST /plans/{id}/users <-adds a plan to a user(*2 see notes*)
    GET /plans <-lists all plans
    GET /plans/{id} <-get specific plan
    GET /plans?area=upper <-get specific plan for upper body
    GET /plans/{id}/exercises <-Get specific exercises for a specific plan
    PUT /plans/{id} <- update specific plan 
    DELETE /plans/{id} <- Deletes a specific plan
exercises
    POST /exercises <-creates a new exercise
    POST /exercises/{id}/plans <-adds an exercise to a plan(*2 see notes*)
    GET /exercises <-lists all exercises
    GET /exercises/{id} <- get specific exercise
    GET /exercises?target=bicep <- gets exercises that targets biceps/can sort by muscles
    
    PUT /exercises/{id} <- update exercises
    DELETE /exercises/{id} <-delete an exercise
trackers
    POST /exercises/{id}/trackers <-create a tracker for an exercise
    GET /users/{id}/trackers <- lists all trackers for a user
    GET /plans/{id}/trackers <-lists all trackers for a plan (*3 see notes*)
    PUT /exercises/{id}/trackers <- updates specific tracker
    DELETE / exercises/{id}/trackers <-deletes specific tracker

    Schemas (2 GET Request/Response and 2 POST Request/Response):
        1A. POST /users - Request
            {
                "name": "string (required)",
                "email": "string (required, unique)",
                "password": "string (required, min 8 characters)"
            }
        1B. POST /users - Response 201 created
            {
                "id": "integer",
                "name": "string",
                "email": "string",
                "created_at": "datetime"
            }
        2A. POST /exercises/{id}/plans - Request
            {
                "exercise_name": "string (required)",
                "target": "string (required)",
                "rep_min" : "integer (optional)",
                "rep_max" : "integer (optional)",
                "set_min" : "integer (optional)",
                "set_max" : "integer (optional)",
                "plans": {
                    "plan_name": "string (required)"
                }
            }
        2B. POST /exercises/{id}/plans - Response 201 created
            {
                "exercise_name": "string (required)",
                "target": "string (required)",
                "rep_min" : "integer (optional)",
                "rep_max" : "integer (optional)",
                "set_min" : "integer (optional)",
                "set_max" : "integer (optional)",
                "id" : "integer (required)",
                "created_at": "datetime"
                "plans": {
                    "plan_name": "string (required)",
                    "area": "string (required)",
                    "id": "integer"
                }
            }
        3A. GET /exercises/{id} - Request 200 ok
            {
                "exercise_name": "string (required)",
                "target": "string (required)",
                "rep_min" : "integer (optional)",
                "rep_max" : "integer (optional)",
                "set_min" : "integer (optional)",
                "set_max" : "integer (optional)",
            }
        3A. GET /exercises/{id}  - Response
            {
                "exercise_name": "string (required)",
                "target": "string (required)",
                "rep_min" : "integer (optional)",
                "rep_max" : "integer (optional)",
                "set_min" : "integer (optional)",
                "set_max" : "integer (optional)",
                "id" : "integer (required)",
                "created_at": "datetime"
            }
        4A. GET /plans/ - Request
            {
                "plan_name": "string (required)",
                "area": "string (required)"
            }
        4B. GET /plans/ - Request 200 ok
            {
                "plan_name": "string (required)",
                "area": "string (required)",
                "id": "integer"
            }


    Authentication and Authorization:
    - All endpoints are public and do not require authentication/authorization except the listed endpoints below.
    -users have their own profile which does not affect other user experiences. This relates to any additons or modifications to plans/exercises

        users
            GET /users/{id} - authentication required/all logged in users can access.
            PUT /users/{id} - authentication required/users who are logged into their own profile can update their own profile
            DELETE /users/{id} - authentication required/only individual user can delete own account
        
        plans
            POST /plans - authentication required/users who have an account
            POST /plans/{id}/users - authentication required/users who have an account
            GET /plans/{id} - authentication required/users who have an account
            GET /plans?area=upper authentication required/users who have an account
            GET /plans/{id}/exercises authentication required/users who have an account
            PUT /plans/{id} authentication required/users who have an account
            DELETE /plans/{id} <- authentication required/admin to delete prepopulated plans/users can delete custom plans
        exercises
            POST /exercises authentication required/users who have an account
            POST /exercises/{id}/plans authentication required/users who have an account
            GET /exercises/{id} - authentication required/users who have an account
            GET /exercises?target=bicep - authentication required/users who have an account
            PUT /exercises/{id} - authentication required/users who have an account
            DELETE /exercises/{id} authentication required/admin to delete prepopulated exercises/users can delete custom exercises
        trackers
            POST /exercises/{id}/trackers - authentication required/users who have an account
            GET /users/{id}/trackers - authentication required/users who have an account
            GET /plans/{id}/trackers - authentication required/users who have an account
            PUT /exercises/{id}/trackers - authentication required/users who have an account
            DELETE / exercises/{id}/trackers <- authentication required/users who have an account

    Error Codes:
    201 Created - user, plan, exercise, or tracker has been completed
    400 Bad Request - missing required fields
    401 Unauthorized - Access is not grandted please login to view
    403 Forbidden - You do not have access to this feature
    404 Not Found - This URI is not found. Please go back
    409 Conflict - User already exsists;Exercise/plan already exists. Try another name
    500 Internal Error - Server Issue. Please try again later


**Relationships:**
- a user can have many plans (one to many)
- a plan has one user (*1 see notes*)
- a plan has many exercises (many to many)
- an exercise has a tracker (many to many)
- a tracker belongs to one exercise and one user


**Notes:**
*1 - the plans are unique per user. Users can use the same plan that is generated but each users individual data will be logged. No user will see other user data. this is secure. 
*2 - you can add a plan to a user and exercises to a plan but you can not add an exercise directly to a user.
*3 - this shows an individual plan that has trackers associated with the exercises not an overall tracker for a plan.
*note: I am taking into account that an exercise can change weights and reps. for this project all weight and reps are consistent regardless of what workout the exercise is in. 
*note: for authentication and authorization: anyone can look at all the plans or all of the exercises but to get special plans and information on exercises you need to be logged in and authenticated.