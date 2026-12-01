print('*'*10,'Task Management System','*'*10)
user=[]
task=[]
completed=[]
while True:
    print('1.Admin Section','\n2.User Section','\n3.Exit')
    ch=int(input('Select Section: '))
    if ch == 1:
        print('Admin Section')
        print('-'*15)
        while True:
            print('1.Add User','\n2.View User','\n3.Add Task','\n4.View All Tasks','\n5.Update Task','\n6.Delete Task','\n7.Search Task','\n8.Exit')
            n=int(input('Select one option: '))
            if n == 1:
                print('Add User')
                print('-'*15)
                au=input('Enter User Name: ')
                if au in user:
                    print('User already exits')
                else:
                    user.append(au)
                    print('User added Successfully')
            elif n == 2:
                print('View User')
                print('-'*15)
                for i in user:
                    print(i)
            elif n == 3:
                print('Add Task')
                print('-'*15)
                u=input('Enter user name:')
                at=input('Enter task: ')
                if u in user:
                    task.append([u,at])
                    print('Task added Successfully')
                else:
                    print('User does not exist')
            elif n == 4:
                print('View All Tasks')
                print('-'*15)
                for t in task:
                    print(t)
            elif n == 5:
                print('Update Task')
                print('-'*15)
                u=input('Enter user Name: ')
                old_task=input('Enter task to update: ')
                found=False
                if u in user:
                    for t in task:
                        if t[0]==u and t[1]==old_task:
                            new_task=input('Enter new task: ')
                            t[1]=new_task
                            print('task updated successfully')
                            found=True
                            break
                        if found == False:
                            print('Task not found')
                else:
                    print('User does not Exist')
            elif n == 6:
                print('Delete Task')
                print('-'*15)
                u=input('Enter user name: ')
                del_task=input('Enter task to delete: ')
                found=False
                if u in user:
                    for t in task:
                        if t[0] == u and t[1] == del_task:
                            task.remove(t)
                            print('Task deleted successfully')
                            found=True
                            break
                    if found == False:
                        print('Task not found')
                else:
                    print('User does not Exist')
            elif n == 7:
                print('Search Task')
                print('-'*15)
                u=input('Enter user name: ')
                search_task=input('Enter task to search: ')
                found=False
                if u in user:
                    for t in task:
                        if t[1] == search_task:
                            print('Task found')
                            found=True
                            break
                    if found == False:
                        print('Task not found')
                else:
                    print('User does not Exist')
            elif n == 8:
                print('Exit')
                print('-'*15)
                break
            else:
                print('Choose correct option')    
    elif ch == 2:
        print('User Section')
        print('-'*15)
        u=input('Enter user name: ')
        if u in user:
            print('Login Successful')
            while True:
                print('1.View My Tasks','\n2.Mark Task Completed','\n3.View Pending Tasks','\n4.Search My Task','\n5.Exit')
                ch=int(input('Select one Option: '))
                if ch == 1:
                    print('View My Tasks')
                    print('-'*15)
                    for t in task:
                        print(t)
                elif ch == 2:
                    print('Mark Task Completed')
                    print('-'*15)
                    t=input('Enter task to mark completed: ')
                    for t in task:
                        completed.append(t)
                        print('Completed')
                        break
                    else:
                        print('not completed')
                elif ch == 3:
                    print('View Pending Tasks')
                    print('-'*15)
                    for t in task:
                        if t in completed:
                            print('Task Completed')
                    else:
                        print('Task not Completed')
                      
                elif ch == 4:
                    print('Search My Task')
                    print('-'*15)
                    tk=input('Enter task to search: ')
                    for t in task:
                        if tk in task:
                            print('Task found')
                    else:
                        print('Not Found')
                elif ch == 5:
                    print('Exit')
                    break
                else:
                    print('Choose Correct Option: ')
        else:
            print('User does not Exist')
                    
    elif ch == 3:
        print('Exit')
        break
    else:
        print('Choose Correct Section: ')
        
print("hello")




























