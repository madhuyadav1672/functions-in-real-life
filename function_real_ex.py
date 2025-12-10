# =========================
# GLOBAL VARIABLE FOR TASKS
# =========================
global_var = "I am a GLOBAL variable"

print("\n===== TASK 1: Local vs Global with Same Name =====")

# 1️⃣ Create a function where a local variable has the same name as a global variable.
def task1_function():
    global_var = "I am a LOCAL variable inside task1_function"  # local variable (same name)
    print("Inside function (local global_var):", global_var)

    # To print the actual global variable from inside, use globals()
    print("Inside function (real global global_var):", globals()['global_var'])

# Outside the function (global scope)
print("Outside function (global global_var):", global_var)
task1_function()
print("After function call (still global global_var):", global_var)


print("\n===== TASK 2: Using 'global' to Modify a Global Counter =====")

# 2️⃣ Use global keyword to modify a global counter variable.

counter = 0  # global counter

def increment_counter():
    global counter  # tells Python to use the global 'counter'
    print("Counter before increment (inside function):", counter)
    counter += 1
    print("Counter after increment (inside function):", counter)

print("Counter at start (global):", counter)
increment_counter()
increment_counter()
print("Counter at end (global):", counter)


print("\n===== TASK 3: Using 'nonlocal' in Nested Functions =====")

# 3️⃣ nested function where inner modifies outer variable using nonlocal

def outer_function():
    value = 10
    print("Outer before inner call, value:", value)

    def inner_function():
        nonlocal value   # refers to 'value' from outer_function, not global
        print("  Inner sees value:", value)
        value = 20
        print("  Inner changed value to:", value)

    inner_function()
    print("Outer after inner call, value:", value)

outer_function()


print("\n===== TASK 4: Local scope, Global scope, and Mixed =====")

# 4️⃣ Three functions:
#    - one uses local scope,
#    - one uses global scope,
#    - one reads global but writes local

num = 100  # global variable for this task

def use_local():
    num = 10  # local variable (different from global 'num')
    print("use_local -> local num:", num)

def use_global():
    global num
    print("use_global -> before change, global num:", num)
    num = 200
    print("use_global -> after change, global num:", num)

def read_global_write_local():
    num_local = num + 50  # reads global 'num', writes to local 'num_local'
    print("read_global_write_local -> read global num:", num)
    print("read_global_write_local -> local num_local:", num_local)

print("Global num at start:", num)
use_local()
print("Global num after use_local (unchanged):", num)
use_global()
print("Global num after use_global (changed):", num)
read_global_write_local()
print("Global num after read_global_write_local (still):", num)


print("\n===== TASK 5: Inner Function Accessing Local, Nonlocal, and Global =====")

# 5️⃣ Inner function should access:
#    - global variable
#    - nonlocal variable (from outer function)
#    - its own local variable

global_message = "I am the GLOBAL message"

def outer():
    outer_message = "I am the OUTER (nonlocal) message"

    def inner():
        nonlocal outer_message
        outer_message = "I was MODIFIED by inner()"
        local_message = "I am the LOCAL message (inside inner)"

        print("Inside inner() -> global_message:", global_message)
        print("Inside inner() -> outer_message (nonlocal):", outer_message)
        print("Inside inner() -> local_message:", local_message)

    print("Before calling inner() -> outer_message:", outer_message)
    inner()
    print("After calling inner() -> outer_message:", outer_message)

outer()
