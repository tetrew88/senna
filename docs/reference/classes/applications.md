# Référence : Applications

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Application`](#application) · [`WebServer`](#webserver) · [`WebWindow`](#webwindow) · [`WidgetLink`](#widgetlink) · [`ApplicationTool`](#applicationtool) · [`GraphicApplication`](#graphicapplication) · [`WebApplication`](#webapplication) · [`WebTool`](#webtool) · [`WidgetClient`](#widgetclient) · [`WidgetServer`](#widgetserver) · [`ApplicationProcess`](#applicationprocess) · [`HomeApplication`](#homeapplication)

## Application

Fichier : [`classes/applications/application.py`](../../../classes/applications/application.py) · Hérite de : `MainClass`

```text
class mother of all the applications started by senna:

    the class is used in two places:
        in the file of the user (example: applications/weather/main.py): its daughter contains the code of the application
        in senna: it describes the application, authorizes it, starts it and stops it (the code of the user is never loaded in senna)

    example of application, the file main.py of the user:
        from classes.applications.application import Application

        class WeatherApplication(Application):
            def on_start(self):
                # wait_stop waits 60 seconds, it gives True when senna asks to stop
                while self.wait_stop(60) == False:
                    self.write_log("the weather is read")

            def on_stop(self):
                self.write_log("goodbye")

    example of use in senna:
        for directory in ApplicationTool.find_applications("applications"):
            application = Application.__init_from_directory__(directory, readOnly=False)

            if application.is_authorized() == False:
                # show application.applicationName, applicationAuthor... then, only if the user accepts:
                application.authorize()

            if application.applicationStartsWithSenna:
                application.start()

    example with a monitor, which starts the application again if it crashes:
        monitor = ProcessMonitor(monitorName="applications", readOnly=False)
        application.watch(monitor)
        monitor.start()

    each application has its own program: if it crashes, senna continues, and if senna ends, the application continues
    (the sheet of the application and its authorization are described in ApplicationTool)
```

**Paramètres de création ajoutés par cette classe**

- `applicationDirectory: str = ''`
- `applicationName: str = ''`
- `applicationVersion: str = '1.0.0'`
- `applicationAuthor: str = ''`
- `applicationDescription: str = ''`
- `applicationStartFile: str = 'main.py'`
- `applicationStartsWithSenna: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `applicationDirectory` | non | folder of the application (str) |
| `applicationName` | oui | name of the application (str) |
| `applicationVersion` | oui | version of the application (str) |
| `applicationAuthor` | oui | author of the application (str) |
| `applicationDescription` | oui | what the application does (str) |
| `applicationStartFile` | oui | python file started, from the folder of the application (str) |
| `applicationStartsWithSenna` | oui | allow to know if the application must be started at the same time as senna, by the program which uses senna (bool) |
| `applicationChecksum` | non | fingerprint of the files of the application when the class was created or reloaded, "" if a file can not be read (str) |
| `applicationState` | non | state of the application at the last refresh: stopped, running or crashed (str) |
| `applicationProcess` | non | program which executes the application, never saved (ApplicationProcess) |

**Méthodes ajoutées par cette classe**

#### `launch` *(statique)*

```python
launch(applicationDirectory: str, authorizedChecksum: str)
```

```text
method used by applicationLauncher.py for execute an application, in its own program
(the content is checked just before the code is loaded: files changed after the authorization are never executed)
```

Renvoie : int (exit code of the program: APPLICATION\_SUCCESS\_CODE, APPLICATION\_FAILURE\_CODE or APPLICATION\_REFUSED\_CODE)

#### `__init_from_directory__`

```python
__init_from_directory__(applicationDirectory: str, readOnly: bool = True)
```

```text
initialize the class from the folder of an application: its sheet is read, its code is not executed
(cls is the class which calls the method: a daughter gives its own type)
```

Renvoie : instance of the class which calls the method (ValueError if the application is not conform, see get\_application\_errors of the ApplicationTool)

#### `set_application_directory`

```python
set_application_directory(applicationDirectory: str)
```

```text
method used by the class for set the folder of the application, and the program which goes with it
```

Renvoie : None

#### `on_start`

```python
on_start()
```

```text
work of the application, written again by the user in its daughter
(the application stays in progress after the end of the method, until senna asks to it to stop)
```

Renvoie : None

#### `on_stop`

```python
on_stop()
```

```text
last work of the application, written again by the user in its daughter: save a file, switch off a light...
(always executed at the end of the application, even if on_start crashed, except if its program is killed)
```

Renvoie : None

#### `create_widget`

```python
create_widget()
```

```text
method written again by the user in its daughter if its application has a widget for the home page: a small container with a few elements
(called before on_start; keep the elements in attributes, on_start can then change them: the home page follows by itself)
```

Renvoie : GraphicContainer (None: no widget)

#### `is_stop_asked`

```python
is_stop_asked()
```

```text
know if the application must stop
```

Renvoie : bool

#### `ask_stop`

```python
ask_stop()
```

```text
method used by the application for stop itself, when its work is finished
```

Renvoie : None

#### `wait_stop`

```python
wait_stop(timeout: float = None)
```

```text
wait until senna asks to the application to stop: use it in on_start in place of time.sleep
(timeout: maximum duration in seconds, None for wait without limit)
```

Renvoie : bool (True if the application must stop, False if the duration is finished)

#### `write_log`

```python
write_log(message: str, level: str = 'INFO')
```

```text
write a message in the log of the application: data/application.log
```

Renvoie : bool (False if the log can not be written)

#### `get_data_path`

```python
get_data_path(fileName: str)
```

```text
get the path of a file in the data folder: the only folder where the application can write
(a file written elsewhere in the folder of the application would remove its authorization)
```

Renvoie : str ("" if the application has no folder or if the name is not a text)

#### `run`

```python
run()
```

```text
method used by launch for execute the application until its end, in its own program: on_start, wait for the request to stop, on_stop
(the errors of the user are written in the log of the application)
```

Renvoie : int (exit code of the program)

#### `prepare_start`

```python
prepare_start()
```

```text
method used by run for do the work of senna before on_start
```

Renvoie : None

#### `send_notification`

```python
send_notification(title: str, text: str = '', level: str = 'information', timeToLive: int = 0)
```

```text
show a message to the users, on the home page and in the browsers: the name of the application is written with it
    - level: see NOTIFICATION_LEVELS
    - timeToLive: duration in seconds after which the message is useless, 0 for keep it

    example:
        self.send_notification("Téléchargement terminé", "Le film est prêt", NOTIFICATION_LEVEL_GOOD)
```

Renvoie : bool (False if a value is not conform or if it can not be saved)

#### `create_notification_manager`

```python
create_notification_manager()
```

```text
choose where the notifications are kept: here, in the folder of the user, shared by all its programs
```

Renvoie : NotificationManager

#### `get_notification_manager`

```python
get_notification_manager()
```

```text
get the object which keeps the notifications, created the first time
```

Renvoie : NotificationManager

#### `start_widget`

```python
start_widget()
```

```text
give the widget of the application to the home page, if create_widget gives one
```

Renvoie : bool (False if the application has no widget)

#### `receive_widget_change`

```python
receive_widget_change(element, value)
```

```text
method called when the user touches the widget on the home page: the element takes the value, then calls its changeMethod
```

Renvoie : None

#### `write_error`

```python
write_error(error)
```

```text
method called when a method used by an element raises an error: the application continues, the error is in the log
```

Renvoie : bool

#### `stop_widget`

```python
stop_widget()
```

```text
remove the widget from the home page, at the end of the application
```

Renvoie : None

#### `listen_system_requests`

```python
listen_system_requests()
```

```text
method used by run for stop correctly when the computer asks it (example: Linux when it is switched off)
```

Renvoie : bool (False if the computer refuses: only the main thread of a program can receive these requests)

#### `get_sheet`

```python
get_sheet()
```

```text
get the values of the sheet from the class
```

Renvoie : dict

#### `save_sheet`

```python
save_sheet()
```

```text
write the values of the class in the sheet of the application
(the content of the application changes: the user must authorize it again)
```

Renvoie : bool (False if the class is locked, if a value is not conform or if the file can not be written)

#### `reload`

```python
reload()
```

```text
read again the sheet and the content of the application, when its files changed
```

Renvoie : bool (False if the class is locked or if the application is not conform anymore)

#### `is_authorized`

```python
is_authorized()
```

```text
know if the exact content of the application is authorized by the user
```

Renvoie : bool

#### `authorize`

```python
authorize()
```

```text
keep the authorization of the user, call it only when the user accepted it
(refused if a file changed since the class was created: the user must see the new content before, see reload)
```

Renvoie : bool

#### `revoke_authorization`

```python
revoke_authorization()
```

```text
remove the authorization: the application in progress continues, but it can not be started again, even by a monitor
```

Renvoie : bool (False if the class is locked or if the application was not authorized)

#### `refresh`

```python
refresh()
```

```text
search again the state of the application on the computer
```

Renvoie : bool (False if the class is locked)

#### `get_state`

```python
get_state()
```

```text
refresh and get the state of the application
(a locked class gives its last known state)
```

Renvoie : str (one of APPLICATION\_STATES)

#### `start`

```python
start()
```

```text
start the application in its own program
(an application which crashes just after its start gives True: get_state allows to know it)
```

Renvoie : bool (False if it is not authorized, if it is already in progress or if it can not be started)

#### `stop`

```python
stop(timeout: float = 10, forceStop: bool = False)
```

```text
ask to the application to stop: it executes on_stop, then its program ends
    - forceStop: True for kill the program if it does not stop by itself
    - a monitor which watches the application does not start it again
```

Renvoie : bool (True if the application is ended by the method)

#### `restart`

```python
restart(timeout: float = 10, forceStop: bool = False)
```

```text
stop the application and start it again: it is not stopped if it is not authorized
(an application which is not in progress is only started)
```

Renvoie : bool (True if the application is started again)

#### `watch`

```python
watch(monitor)
```

```text
give the application to a ProcessMonitor: it starts it, and starts it again if it crashes
(the application is known in the monitor by its applicationName)
```

Renvoie : bool (False if the application is not authorized, if it is already watched or if the monitor refuses it)

#### `unwatch`

```python
unwatch()
```

```text
stop watching the application: it is not stopped, it continues
```

Renvoie : bool (False if the class is locked, if the application is not watched or if the monitor refuses)

#### `is_watched`

```python
is_watched()
```

```text
know if a monitor watches the application
(the application can also be removed directly from the monitor)
```

Renvoie : bool

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`

## WebServer

Fichier : [`classes/applications/web/webServer.py`](../../../classes/applications/web/webServer.py) · Hérite de : `MainClass`

```text
server which shows the applications in the browsers of the house:

    example of use:
        server = WebServer(readOnly=False)
        server.set_password_record(WebTool.create_password_record("a long password"))
        server.set_applications_method(lambda: ["applications/house"])
        server.start()
        print(server.get_url())

    the user rather starts webLauncher.py, see WebApplication

    way of a visitor:
        1. its browser receives the page (webPage.html)
        2. the page opens a link, and gives the password: check_visitor (then only the session: check_session)
        3. the server starts a program which shows the home page, and stays between the browser and the program, see WebWindow
        4. the home page asks an authorized application: the server starts a second program, shown over the home page until the visitor comes back
        (without set_home_directory, the visitor chooses an application in a list)

    security:
        - closed by default: only the computer itself can enter, serverIsOpen=True opens the server to the house
        - an open server refuses to start without certificate: the password always crosses the network in https
        - an address of internet is always refused
        - nothing is started before the password: a stranger can not use the memory of the computer
        - after WEB_MAX_FAILURES wrong passwords, the address waits WEB_FAILURES_PAUSE seconds
```

**Paramètres de création ajoutés par cette classe**

- `serverPort: int = 8443`
- `serverIsOpen: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `serverPort` | oui | port of the computer where the browsers enter (int) |
| `serverIsOpen` | oui | allow to know who can enter: only the computer itself, or all the house (bool) |

**Méthodes ajoutées par cette classe**

#### `set_password_record`

```python
set_password_record(passwordRecord: dict)
```

```text
choose the password of the visitors, see create_password_record of the WebTool
(the sessions already opened are closed)
```

Renvoie : bool (False if the class is locked or if the value is not a dict)

#### `set_user_identifier`

```python
set_user_identifier(userIdentifier: UserIdentifier)
```

```text
give an account to each visitor: the password of the house is not used anymore
(userIdentifier: UserManager on the computer which keeps the accounts, UserClient on the others)
```

Renvoie : bool (False if the class is locked or if the value is not conform)

#### `set_certificate_path`

```python
set_certificate_path(certificatePath: str)
```

```text
choose the certificate of the https, see create_certificate of the WebTool
```

Renvoie : bool (False if the class is locked or if the value is not a text)

#### `set_applications_method`

```python
set_applications_method(applicationsMethod)
```

```text
choose the method which gives the applications proposed to the visitors: a list of folders
(the applications which are not authorized are never proposed)
```

Renvoie : bool (False if the class is locked or if the value is not a method)

#### `set_home_directory`

```python
set_home_directory(homeDirectory: str)
```

```text
show the whole home page of senna to the visitors, in place of a list of applications
(an application opened from the home page takes its place in the browser, until the visitor comes back)
```

Renvoie : bool (False if the class is locked or if the value is not a text)

#### `start`

```python
start()
```

```text
start the server in the background
```

Renvoie : bool (False if the class is locked, if the server is already started, or if the computer refuses: port already used, websockets not installed...)

#### `is_started`

```python
is_started()
```

```text
know if the server waits the visitors
```

Renvoie : bool

#### `stop`

```python
stop()
```

```text
stop the server and close the windows of the visitors
```

Renvoie : bool (False if the server was not started, or if it does not answer)

#### `get_url`

```python
get_url()
```

```text
get the address to write in a browser
```

Renvoie : str

#### `check_visitor`

```python
check_visitor(userName: str, password: str, address: str)
```

```text
check a visitor, before any other work: with its account, or with the password of the house
(userName is only used with the accounts, see set_user_identifier)
```

Renvoie : str (session given to the browser, "" if the visitor is refused)

#### `get_waiting_time`

```python
get_waiting_time(userName: str, address: str)
```

```text
know how long a visitor must wait after too many wrong passwords
```

Renvoie : int (in seconds, 0 if it can try)

#### `create_session`

```python
create_session()
```

```text
remember a visitor: its browser does not ask again the password during WEB_SESSION_DURATION
```

Renvoie : str

#### `check_session`

```python
check_session(session: str)
```

```text
recognize a visitor at each link
```

Renvoie : str (name of the user, "" if the session is unknown or finished)

#### `close_session`

```python
close_session(session: str)
```

```text
forget a visitor who logs out
```

Renvoie : bool (False if the session is unknown)

#### `is_visitor_allowed`

```python
is_visitor_allowed(session: str, isAction: bool = False)
```

```text
know if a visitor can open the applications: a guest can not by default, as on the home page
(isAction: the visitor is opening one, a refusal gives an event)
```

Renvoie : bool

#### `answer_request`

```python
answer_request(connection, request)
```

```text
method called before the opening of each link: it gives the page, or lets the page open its link
```

Renvoie : Response of websockets (None: the link can be opened)

#### `serve_visitor`

```python
serve_visitor(connection)
```

```text
work of the thread of a visitor: its password, then the home page (or the choice of an application, if the server has no home page)
```

Renvoie : None

#### `show_home`

```python
show_home(connection)
```

```text
show the home page to a visitor, a guest too: the home page knows the rights of each one
```

Renvoie : None

#### `show_applications`

```python
show_applications(connection)
```

```text
propose the applications to a visitor, then show the one that it chooses
```

Renvoie : None

#### `logout_visitor`

```python
logout_visitor(connection)
```

```text
close the session of a visitor, its browser shows again the login
```

Renvoie : None

#### `identify_visitor`

```python
identify_visitor(connection)
```

```text
wait the session or the password of a visitor
```

Renvoie : bool (False if the visitor is refused: a message tells why)

#### `get_applications`

```python
get_applications()
```

```text
get the applications proposed to the visitors: only the authorized ones
```

Renvoie : dict ({name of the folder: (name of the application, folder)})

#### `refuse`

```python
refuse(connection, textName: str, *values)
```

```text
tell to a visitor why it is refused
```

Renvoie : bool (False if the visitor left)

#### `send_text`

```python
send_text(connection, message: dict)
```

```text
send a message to the browser
```

Renvoie : bool (False if the visitor left)

#### `send_content`

```python
send_content(connection, content)
```

```text
send a text or a picture to the browser
```

Renvoie : bool (False if the visitor left)

#### `receive_message`

```python
receive_message(connection, timeout: float = None)
```

```text
wait a message of the browser
```

Renvoie : dict ({} if the visitor left, if it is too slow, or if the message is not conform)

#### `open_window`

```python
open_window(connection, applicationDirectory: str, size: dict)
```

```text
show a window to a visitor, in a new program, until one of them leaves
(applicationDirectory: "" for the home page)
```

Renvoie : None

#### `start_window`

```python
start_window(applicationDirectory: str, size: dict)
```

```text
start the program which shows an application, or the home page (""), without screen
```

Renvoie : subprocess.Popen (None if the program can not be started)

#### `send_to_window`

```python
send_to_window(program: Popen, message: dict)
```

```text
send a message to the program of a window, see use_message of the WebWindow
```

Renvoie : bool (False if the program is ended)

#### `introduce_visitor`

```python
introduce_visitor(connection, program: Popen)
```

```text
give to a new window the session of its visitor, if it has an account, and the size of its screen
```

Renvoie : bool (False if the program is ended)

#### `give_messages`

```python
give_messages(connection)
```

```text
give to the visible window what the visitor does, until one of them leaves
```

Renvoie : None

#### `is_window_allowed`

```python
is_window_allowed(connection, session: str)
```

```text
know if a visitor can keep its windows: everybody keeps the home page, not the applications
```

Renvoie : bool

#### `give_message`

```python
give_message(connection, message: dict)
```

```text
give one message of the visitor to the visible window
```

Renvoie : bool (False if the first window is ended)

#### `give_pictures`

```python
give_pictures(program: Popen, connection)
```

```text
work of the thread which gives to the browser the pictures of a window, until one of them leaves
```

Renvoie : None

#### `give_content`

```python
give_content(program: Popen, connection, content: bytes)
```

```text
give a message of a window to the browser: the first byte tells what it is, see WEB_PICTURE_MARK, WEB_TEXT_MARK and WEB_REQUEST_MARK
```

Renvoie : bool (False if the visitor left)

#### `answer_window`

```python
answer_window(connection, request: dict)
```

```text
do what the home page of a visitor asks: open an application in the same browser, or close the session
```

Renvoie : None

#### `open_application`

```python
open_application(connection, name: str)
```

```text
show an application over the home page of a visitor
(name: name of its folder)
```

Renvoie : bool (False if the application can not be started: the home page is told)

#### `close_application`

```python
close_application(connection, application: Popen, isFailed: bool = False)
```

```text
end the application shown over the home page of a visitor, and show the home page again
(isFailed: the application showed nothing, the home page tells it to the visitor)
```

Renvoie : bool (False if the application is not shown)

#### `end_window`

```python
end_window(program: Popen)
```

```text
end the program of a visitor: it stops when its input is closed, and it is killed if it does not answer
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## WebWindow

Fichier : [`classes/applications/web/webWindow.py`](../../../classes/applications/web/webWindow.py) · Hérite de : `MainClass`

```text
window of an application, shown in the browser of a visitor:

    the application is not modified: same elements, same theme, same mods
    each visitor has its own window, in its own program, started by the WebServer with webWindowLauncher.py:
        1. Qt draws in memory: no screen is needed
        2. the window is as high as its content, and the width is the one of the screen of the visitor: its browser scrolls it alone, without waiting
        3. only the parts which changed are sent, in jpg
        4. the touches and the texts of the visitor are given to the window, as those of a real finger and a real keyboard

    this program speaks to the server by its input and its output: no port is opened
    the data folder is shared with the application started on the computer: a value kept only in memory is not the same in the two windows

    example of use (done by launch):
        webWindow = WebWindow(readOnly=False)
        webWindow.set_link(application, inputFile, outputFile)
        application.run_for_visitor(webWindow)
```

**Méthodes ajoutées par cette classe**

#### `launch` *(statique)*

```python
launch(applicationDirectory: str, authorizedChecksum: str)
```

```text
method used by webWindowLauncher.py for show an application to one visitor, until it leaves
(the content is checked just before the code is loaded: files changed after the authorization are never executed)
```

Renvoie : int (exit code of the program: APPLICATION\_SUCCESS\_CODE, APPLICATION\_FAILURE\_CODE or APPLICATION\_REFUSED\_CODE)

#### `launch_home` *(statique)*

```python
launch_home(homeDirectory: str)
```

```text
method used by webWindowLauncher.py for show the home page of senna to one visitor, until it leaves
(the home page of the screen, and those of the other visitors, are not touched)
```

Renvoie : int (exit code of the program: APPLICATION\_SUCCESS\_CODE or APPLICATION\_FAILURE\_CODE)

#### `take_program_files` *(statique)*

```python
take_program_files()
```

```text
method used by launch for keep the input and the output of the program for the server: the code of the user, and the programs that it starts, can not use them anymore
```

Renvoie : tuple (input file, output file)

#### `set_link`

```python
set_link(application, inputFile, outputFile)
```

```text
choose the application shown, and the two files which speak to the server
```

Renvoie : bool (False if the class is locked)

#### `receive_user`

```python
receive_user()
```

```text
method used before the creation of the window: a visitor who has an account gives its session to the application
```

Renvoie : bool (False if the visitor has no account: its first message is kept for the window)

#### `open`

```python
open(window)
```

```text
method called by the application when its window is ready: it is shown in the browser, not on a screen
```

Renvoie : bool (False if the visitor already left, or if the window can not be created)

#### `receive_message`

```python
receive_message()
```

```text
wait the next message of the visitor
```

Renvoie : dict ({} if the visitor left)

#### `listen_visitor`

```python
listen_visitor()
```

```text
work of the thread which receives the messages of the visitor, until it leaves: the application then stops
```

Renvoie : None

#### `use_message`

```python
use_message(message: dict)
```

```text
give to the window what the visitor does, see read_window_message of the WebTool
```

Renvoie : bool (False if nothing was done)

#### `ask_server`

```python
ask_server(request: dict)
```

```text
method used by the home page for ask something to the server, see answer_window of the WebServer
```

Renvoie : bool (False if the server is ended)

#### `show_again`

```python
show_again(applicationName: str, isFailed: bool)
```

```text
method used when the visitor comes back from an application: the browser forgot the home page, all is sent again
```

Renvoie : None

#### `refresh`

```python
refresh()
```

```text
method called regularly: it sends to the browser what changed in the window
```

Renvoie : None

#### `create_picture_message`

```python
create_picture_message(picture, areas: list)
```

```text
gather in one message the parts of the window which changed
(width and height of the picture, number of parts, then for each part: left, top, width, height, size of its data, data in jpg)
```

Renvoie : bytes

#### `send_layout`

```python
send_layout()
```

```text
send the places of the text fields, of the fixed part and of the elements which keep the finger, if they changed
(the browser puts a real field on each text field: the keyboard of a phone opens by itself)
```

Renvoie : bool (False if the server is ended)

## WidgetLink

Fichier : [`classes/applications/widgets/widgetLink.py`](../../../classes/applications/widgets/widgetLink.py) · Hérite de : `MainClass`

```text
class mother of the two ends of the link between an application and the home page:

    the application stays in its own program: WidgetServer is in the application, WidgetClient is in the home page
        application -> home page: description of the widget (to_dict of its container), at each change
        home page -> application: name of the touched element, and its new value

    the link never leaves the computer (address 127.0.0.1), and its key is new at each start of the application
    the address and the key are in the data folder of the application, see APPLICATION_WIDGET_FILE_NAME
```

**Paramètres de création ajoutés par cette classe**

- `applicationDirectory: str = ''`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `applicationDirectory` | oui | folder of the application (str) |

**Méthodes ajoutées par cette classe**

#### `send_message`

```python
send_message(connection, message: dict)
```

```text
send a message to the other program
```

Renvoie : None (OSError if the other program is ended)

#### `receive_message`

```python
receive_message(connection)
```

```text
read a message of the other program
```

Renvoie : dict (OSError or EOFError if the other program is ended, ValueError if the message is not conform)

#### `start`

```python
start()
```

```text
start the link in the background
```

Renvoie : bool (False if the class is locked or already started)

#### `is_started`

```python
is_started()
```

```text
know if the link works in the background
```

Renvoie : bool

#### `stop`

```python
stop(timeout: float = 3)
```

```text
stop the link
(timeout: maximum duration in seconds given to the message in progress)
```

Renvoie : bool (True if the link is stopped, False if it was not started or if it does not answer)

#### `wake`

```python
wake()
```

```text
method called by stop, for interrupt a long wait
```

Renvoie : None

#### `run`

```python
run(stopRequest: Event)
```

```text
work of the link, in its thread, until the request to stop
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `update`, `to_dict`, `from_dict`

## ApplicationTool

Fichier : [`classes/tools/applicationTools/applicationTool.py`](../../../classes/tools/applicationTools/applicationTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of an application tool: find, check and authorize the applications:

    folder of an application:
        applications/
            weather/
                application.json    (sheet of the application)
                main.py             (class of the user, daughter of Application)
                data/               (files written by the application: created at its first start)

    example of sheet, only the name is mandatory:
        {
            "name": "weather",
            "version": "1.0.0",
            "author": "tetrew",
            "description": "show the weather",
            "startFile": "main.py",
            "startsWithSenna": true
        }

    authorization of an application:
        an application is a python program: it can do all that senna can do, the user must authorize it before its first start
            - the authorization is given for the exact content of the folder: if a file changes, senna asks again
            - only the data folder can change freely: never put python code in it
            - the links (symlink, junction) are refused: the content could be changed elsewhere
            - the authorizations are kept in the folder of the user, outside of the applications
```

**Méthodes ajoutées par cette classe**

#### `is_application_conform` *(statique)*

```python
is_application_conform(applicationDirectory: str)
```

```text
know if a folder contains an application which can be started, see get_application_errors for know what is wrong
```

Renvoie : bool

#### `find_applications` *(statique)*

```python
find_applications(directory: str)
```

```text
find the applications of a folder which are conform, each one is in its own subfolder
(a found application is not authorized, and nothing of its code is executed)
```

Renvoie : list of str (sorted paths of the folders, \[\] if nothing is found)

#### `find_refused_applications` *(statique)*

```python
find_refused_applications(directory: str)
```

```text
find the applications of a folder which can not be started, get_application_errors gives the reasons
```

Renvoie : list of str (sorted paths of the folders, \[\] if nothing is found)

#### `find_sheet_directories` *(statique)*

```python
find_sheet_directories(directory: str)
```

```text
method used by the find methods for get the subfolders which contain a sheet, conform or not
```

Renvoie : list of str (sorted paths of the folders)

#### `find_application_process` *(statique)*

```python
find_application_process(applicationDirectory: str)
```

```text
find the program in progress of an application, even if it was started before the last start of senna
(the application writes its number in its data folder: the command of the program is checked, the file could name another program)
```

Renvoie : int (number of the process, UNKNOWN\_PROCESS\_PID if the application is not in progress)

#### `get_sheet_errors` *(statique)*

```python
get_sheet_errors(sheet: dict)
```

```text
know what is wrong in a sheet, for help the author of the application
(the values are not written in the texts, only their names)
```

Renvoie : list of str (\[\] if the sheet is conform)

#### `get_application_errors` *(statique)*

```python
get_application_errors(applicationDirectory: str)
```

```text
know why an application can not be started, for help its author
```

Renvoie : list of str (\[\] if the application is conform)

#### `get_application_checksum` *(statique)*

```python
get_application_checksum(applicationDirectory: str)
```

```text
get the fingerprint of all the files of an application: it changes if a file is added, removed, renamed or modified
(the data folder is not read: the application writes in it)
```

Renvoie : str ("" if the folder is empty, if a file can not be read or if there is a link)

#### `get_application_files` *(statique)*

```python
get_application_files(applicationDirectory: str)
```

```text
method used by get_application_checksum for get all the files of an application, except its data
```

Renvoie : list of str (\[\] if a folder can not be read or if there is a link)

#### `get_application_files_state` *(statique)*

```python
get_application_files_state(applicationDirectory: str)
```

```text
method used by the monitors for know quickly if a file of an application changed: only the names, the sizes and the dates are read
(it never replaces get_application_checksum for an authorization: the date of a file can be modified by a program)
```

Renvoie : str ("" if the folder is empty, if a folder can not be read or if there is a link)

#### `get_application_command` *(statique)*

```python
get_application_command(applicationDirectory: str)
```

```text
get the command which starts an application, in its own program
(the checksum is in the command: the program refuses to execute files changed after the start request)
```

Renvoie : list of str (\[\] if the application is not conform)

#### `get_application_file_path` *(statique)*

```python
get_application_file_path(applicationDirectory: str, fileName: str)
```

```text
get the path of a file of the data folder of an application (the file does not need to exist)
```

Renvoie : str ("" if a value is not conform)

#### `join_path` *(statique)*

```python
join_path(directory: str, *names)
```

```text
method used by the other methods for create the path of a file from its folder
```

Renvoie : str ("" if a value is not a text, or if the folder is empty)

#### `get_launcher_path` *(statique)*

```python
get_launcher_path()
```

```text
get the path of the program which executes the applications: it is in the folder launchers, next to the classes folder
```

Renvoie : str

#### `get_authorizations_path` *(statique)*

```python
get_authorizations_path()
```

```text
get the path of the file which keeps the authorizations
    - the path chosen with set_authorizations_path
    - or a file in the folder of the user: an application copied on the computer can not contain its own authorization
```

Renvoie : str

#### `get_authorized_checksum` *(statique)*

```python
get_authorized_checksum(applicationDirectory: str)
```

```text
get the checksum authorized by the user for an application
```

Renvoie : str ("" if the application is not authorized)

#### `get_authorization_name` *(statique)*

```python
get_authorization_name(applicationDirectory: str)
```

```text
get the name of an application in the file of the authorizations: the complete path of its folder
(the name of the sheet is not used: two applications can have the same one)
```

Renvoie : str ("" if the path is not conform)

#### `set_authorizations_path` *(statique)*

```python
set_authorizations_path(path: str)
```

```text
choose the file which keeps the authorizations, "" for the file in the folder of the user
(to do at the start of the program, never choose a file inside the folder of the applications)
```

Renvoie : bool (False if the path is not conform)

#### `complete_sheet` *(statique)*

```python
complete_sheet(sheet: dict)
```

```text
keep the known values of a sheet, and add the basic value of the missing ones
```

Renvoie : dict

#### `read_application_sheet` *(statique)*

```python
read_application_sheet(applicationDirectory: str)
```

```text
read the sheet of an application, with the basic value of the missing ones
```

Renvoie : dict ({} if the application is not conform)

#### `write_application_sheet` *(statique)*

```python
write_application_sheet(applicationDirectory: str, sheet: dict)
```

```text
write the sheet of an application, the other values already in the file are kept
(the content of the application changes: the user must authorize it again)
```

Renvoie : bool (False if the sheet is not conform or if the file can not be written)

#### `is_application_authorized` *(statique)*

```python
is_application_authorized(applicationDirectory: str)
```

```text
know if the exact content of an application is authorized by the user
(all the files are read: the method is a little long for a big application)
```

Renvoie : bool

#### `authorize_application` *(statique)*

```python
authorize_application(applicationDirectory: str, checksum: str)
```

```text
keep the authorization of the user, call it only when the user accepted it
(checksum: content shown to the user, see get_application_checksum: if a file changed since, the authorization is refused)
```

Renvoie : bool (False if the application is not conform, if its content changed or if the file can not be written)

#### `revoke_application_authorization` *(statique)*

```python
revoke_application_authorization(applicationDirectory: str)
```

```text
remove the authorization of an application: if it is in progress it continues, but it can not be started again
```

Renvoie : bool (False if it was not authorized or if the file can not be written)

#### `read_authorizations` *(statique)*

```python
read_authorizations()
```

```text
read all the authorizations: {path of the folder: authorized checksum}
```

Renvoie : dict ({} if the file does not exist or if it is damaged: nothing is then authorized)

#### `write_authorizations` *(statique)*

```python
write_authorizations(authorizations: dict)
```

```text
method used by the authorization methods for write all the authorizations
```

Renvoie : bool

#### `load_application_class` *(statique)*

```python
load_application_class(applicationDirectory: str, motherClass: type)
```

```text
load the class written by the user in the start file: the code of the file is executed
(only the program of the application calls it, never senna: a bad file can not disturb senna)
(if a class of the file is the mother of another one, the daughter is taken)
```

Renvoie : class (None if the file has an error, or if it does not contain exactly one application: the reason is in the log)

#### `write_process_record` *(statique)*

```python
write_process_record(applicationDirectory: str, fileName: str, pid: int, processIdentity: str)
```

```text
write which program is concerned by a file of the data folder, the folder is created if it does not exist
```

Renvoie : bool

#### `read_process_record` *(statique)*

```python
read_process_record(applicationDirectory: str, fileName: str)
```

```text
read which program is concerned by a file of the data folder
```

Renvoie : dict ({} if the file does not exist or if it is not conform)

#### `write_running_file` *(statique)*

```python
write_running_file(applicationDirectory: str)
```

```text
write that the current program executes the application: senna finds it again after its own restart
```

Renvoie : bool

#### `remove_running_file` *(statique)*

```python
remove_running_file(applicationDirectory: str)
```

```text
write that the application ended normally
```

Renvoie : bool (False if the file does not exist)

#### `is_running_file_present` *(statique)*

```python
is_running_file_present(applicationDirectory: str, processIdentity: str)
```

```text
know if a program did not write its normal end: it is in progress, or it crashed
```

Renvoie : bool

#### `ask_application_to_stop` *(statique)*

```python
ask_application_to_stop(applicationDirectory: str, pid: int, processIdentity: str)
```

```text
method used by senna for ask to the application to stop, without wait for its end
(a file is used because Windows can not ask to a program without window to stop)
(the program is named in the file: a request forgotten never stops the next start)
```

Renvoie : bool (True if the request is written)

#### `is_application_stop_asked` *(statique)*

```python
is_application_stop_asked(applicationDirectory: str)
```

```text
method used by the program of the application for know if senna asked to it to stop
```

Renvoie : bool

#### `remove_stop_file` *(statique)*

```python
remove_stop_file(applicationDirectory: str)
```

```text
remove the request to stop when the application is ended
```

Renvoie : bool (False if the file does not exist)

#### `write_application_log` *(statique)*

```python
write_application_log(applicationDirectory: str, message: str, level: str = 'INFO')
```

```text
write a message in the log of the application: data/application.log
(the data folder is created if it does not exist, and a log too big becomes an archive)
```

Renvoie : bool (False if the log can not be written)

## GraphicApplication

Fichier : [`classes/applications/graphicApplication.py`](../../../classes/applications/graphicApplication.py) · Hérite de : `Application`

```text
application with a window, class mother of the graphic applications created by the users:

    example of application (file application.py, next to application.json):
        from classes.applications.graphicApplication import GraphicApplication

        class LightApplication(GraphicApplication):
            def create_content(self, window):
                button = self.get_element_class("Button")(elementName="light", inputText="Light", readOnly=False)
                button.set_change_method(self.change_light)
                window.add_element(button)

            def change_light(self, name):
                self.write_log("the button is touched")

    the user starts it as any other application, see Application
    closing the window stops the application, and senna closes the window when it stops the application

    the user can personalise it without changing its files:
        ~/.senna/graphicTheme.json: colors, fonts and sizes of all the applications, see GraphicTheme
        data/mods: mods of the application, enabled only if the user authorized them, see ModManager
```

**Méthodes ajoutées par cette classe**

#### `create_content`

```python
create_content(window: GraphicWindow)
```

```text
method written again by the user in its daughter: it adds the elements in the window, before its opening
```

Renvoie : None

#### `create_window`

```python
create_window()
```

```text
create the window, the user can write it again for choose the size, the columns or the full screen
(use get_element_class: a mod can then replace the class of the window)
```

Renvoie : GraphicWindow

#### `create_theme`

```python
create_theme()
```

```text
create the theme: the one of senna or of a mod, then the changes chosen by the user in ~/.senna/graphicTheme.json
```

Renvoie : GraphicTheme

#### `get_window`

```python
get_window()
```

```text
get the window of the application
```

Renvoie : GraphicWindow (None before the start of the application)

#### `get_element`

```python
get_element(name: str)
```

```text
get an element of the window from its name
```

Renvoie : GraphicElement (None if the name is unknown)

#### `get_element_class`

```python
get_element_class(className: str)
```

```text
get the class of an element, replaced or not by a mod

    example:
        button = self.get_element_class("Button")(elementName="open", inputText="Open", readOnly=False)
```

Renvoie : class (KeyError if the name is unknown)

#### `repeat`

```python
repeat(method, interval)
```

```text
call a method again and again during the life of the window (example: read a temperature)
(interval: in seconds; the method must be short: the window waits its end, use a thread for a long work)
```

Renvoie : bool (False if the method can not be called)

#### `get_mod_manager`

```python
get_mod_manager()
```

```text
get the manager of the mods of the application, installed in data/mods
```

Renvoie : ModManager

#### `get_class_registry`

```python
get_class_registry()
```

```text
get the registry of the application, which contains the classes of its mods
```

Renvoie : ClassRegistry

#### `enable_mods`

```python
enable_mods()
```

```text
enable the mods authorized by the user, before the creation of the window
```

Renvoie : None

#### `run_for_visitor`

```python
run_for_visitor(webWindow)
```

```text
method used by WebWindow for execute the application in a second program, for only one visitor: the window is shown in its browser
(the application started by senna is not touched: this program does not write its running file, but the two share the data folder)
```

Renvoie : int (exit code of the program)

#### `on_visitor_return`

```python
on_visitor_return(applicationName: str, isFailed: bool)
```

```text
method called when a visitor comes back from an application opened over this one, in the same browser: only the home page uses it
(applicationName: name of the folder of the application, isFailed: its window could not be opened)
```

Renvoie : None

#### `check_stop`

```python
check_stop()
```

```text
method called regularly during the life of the window: it closes it if senna asks to the application to stop
```

Renvoie : None

#### `close_window`

```python
close_window()
```

```text
method called when the user closes the window: the application stops
```

Renvoie : None

#### `end_window`

```python
end_window()
```

```text
stop the timers, remove the window and disable the mods, at the end of the application
```

Renvoie : None

#### `create_user_identifier`

```python
create_user_identifier()
```

```text
method written again by an application which asks a login: the object which checks the accounts
(UserManager on the computer which keeps the accounts, UserClient on the others)
```

Renvoie : UserIdentifier (None: the application does not ask a login)

#### `get_user_identifier`

```python
get_user_identifier()
```

```text
get the object which checks the accounts, created the first time
```

Renvoie : UserIdentifier (None: the application does not ask a login)

#### `set_user_session_token`

```python
set_user_session_token(sessionToken: str)
```

```text
method used before run by the program which shows the application to a visitor of the network: the visitor is already connected
(then the application never asks a password itself, and it never keeps the token)
```

Renvoie : bool

#### `get_user_session`

```python
get_user_session()
```

```text
get the session of the connected user, with its current category and rights

    example:
        session = self.get_user_session()

        if session is not False:
            session.userName

    for know what this user can do, see is_allowed and check_right
```

Renvoie : UserSession (False if nobody is connected)

#### `get_right_manager`

```python
get_right_manager()
```

```text
get the class which knows the rights and checks them, with the ones of the mods
```

Renvoie : UserRightManager

#### `get_right_user`

```python
get_right_user()
```

```text
get the person whose rights are checked
(without login, everything is allowed on the screen. A visitor who entered with the password of the house has the rights of an inhabitant, never the ones of an administrator)
```

Renvoie : UserSession (None: nobody has to login here, everything is allowed. False: nobody is connected)

#### `is_allowed`

```python
is_allowed(rightName: str)
```

```text
know if the connected user has a right, without event: for choose what is shown

    example:
        if self.is_allowed(USER_RIGHT_CONTROL_LIGHTS):
            window.add_element(button)
```

Renvoie : bool

#### `check_right`

```python
check_right(rightName: str)
```

```text
method used when the connected user does something which needs a right: a refusal gives an event, see on_event of the UserRightManager

    example:
        if self.check_right(USER_RIGHT_OPEN_DOORS):
            deviceManager.request_value(garage.uuid, "movement", "opening")
```

Renvoie : bool

#### `get_user_theme_path`

```python
get_user_theme_path()
```

```text
get the path of the theme chosen by the user for all the applications
```

Renvoie : str

**Méthodes de ses mères réécrites par cette classe** : `prepare_start`, `start_widget`, `receive_widget_change`, `on_start`

## WebApplication

Fichier : [`classes/applications/webApplication.py`](../../../classes/applications/webApplication.py) · Hérite de : `Application`

```text
application which shows the other applications in the browsers of the house:

    the user opens it with webLauncher.py:
        python webLauncher.py              only on this computer
        python webLauncher.py --house      on all the computers and phones of the house, with https

    the visitors see the applications of the home page (folder .senna/applications) which are authorized, and only those with a window
    the data folder (.senna/web/data) contains the fingerprint of the password, and the certificate

    another program can use it in the same way: homeAutomationSystem shows its applications with a daughter of this class
```

**Méthodes ajoutées par cette classe**

#### `launch_web` *(statique)*

```python
launch_web(webDirectory: str = '', isOpenToTheHouse: bool = False, port: int = 8443, newPasswordIsAsked: bool = False)
```

```text
method used by webLauncher.py for show the applications in the browsers, until ctrl+c
(webDirectory: "" for the folder .senna/web of the user)
```

Renvoie : int (exit code of the program)

#### `get_user_path` *(statique)*

```python
get_user_path(name: str)
```

```text
get the path of a folder of senna in the folder of the user
```

Renvoie : str

#### `set_start_choices`

```python
set_start_choices(isOpenToTheHouse: bool = False, port: int = 8443)
```

```text
choose who can enter: only this computer, or all the computers and phones of the house
```

Renvoie : bool (False if the class is locked or if a value is not conform)

#### `prepare_password`

```python
prepare_password(newPasswordIsAsked: bool = False)
```

```text
create the password of the visitors, the first time or if the user asks a new one
```

Renvoie : str (new password, "" if the old one is kept or if the file can not be written)

#### `prepare_certificate`

```python
prepare_certificate()
```

```text
get the certificate of the https, created again if it ends soon or if the address of the computer changed
```

Renvoie : str (path of the file, "" if it can not be created)

#### `create_user_identifier`

```python
create_user_identifier()
```

```text
choose who checks the accounts: here, the accounts are kept on this computer, the same as on the home page
(another computer writes it again and returns a UserClient: homeAutomationSystem checks the accounts)
```

Renvoie : UserIdentifier (None: only one password for the house)

#### `get_user_identifier`

```python
get_user_identifier()
```

```text
get the object which checks the accounts, created the first time
```

Renvoie : UserIdentifier (None: no account exists, only one password for the house)

#### `create_server`

```python
create_server()
```

```text
create the server, a daughter can write it again
```

Renvoie : WebServer

#### `prepare_home`

```python
prepare_home()
```

```text
get the folder of the home page shown to the visitors, the same as on the screen
(a daughter which returns "" only shows the list of the applications)
```

Renvoie : str

#### `find_applications`

```python
find_applications()
```

```text
find the applications of the user, the same as on the home page
```

Renvoie : list of str (folders)

**Méthodes de ses mères réécrites par cette classe** : `on_start`, `on_stop`

## WebTool

Fichier : [`classes/tools/webTools/webTool.py`](../../../classes/tools/webTools/webTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a web tool: the only class of senna which speaks to websockets, the library which speaks to the browsers:

    example of use:
        password = WebTool.create_password()
        record = WebTool.create_password_record(password) -> only this record is kept in a file
        WebTool.check_password(password, record) -> True

    websockets is optional: python -m pip install websockets (without it, create_server returns None and senna continues)
    all what comes from a browser is read here: read_message, read_visitor_size and read_window_message only keep the awaited values
```

**Méthodes ajoutées par cette classe**

#### `check_password` *(statique)*

```python
check_password(password: str, record: dict)
```

```text
check if a password is the one of a record, see create_password_record
(slow on purpose: a program can not try a lot of passwords)
```

Renvoie : bool (False too if a value is not conform)

#### `is_house_address` *(statique)*

```python
is_house_address(address: str)
```

```text
know if a visitor is in the house: an address of internet is refused, even if the box of the house lets it enter
```

Renvoie : bool

#### `is_web_installed` *(statique)*

```python
is_web_installed()
```

```text
know if the library which speaks to the browsers (websockets) is installed on the computer
```

Renvoie : bool

#### `is_certificate_usable` *(statique)*

```python
is_certificate_usable(filePath: str, address: str)
```

```text
know if a certificate can still be used by the computer
```

Renvoie : bool (False if the file is not a certificate, if it ends soon, or if the address of the computer changed)

#### `get_house_address` *(statique)*

```python
get_house_address()
```

```text
get the address of the computer in the house
(nothing is sent: the computer only chooses its network card)
```

Renvoie : str (WEB\_LOCAL\_ADDRESS if there is no network)

#### `get_window_command` *(statique)*

```python
get_window_command(applicationDirectory: str)
```

```text
get the command which shows an authorized application to a visitor, in its own program
(the authorized checksum is in the command: the program refuses files changed after the authorization)
```

Renvoie : list of str (\[\] if the application is not conform or not authorized)

#### `get_home_command` *(statique)*

```python
get_home_command(homeDirectory: str)
```

```text
get the command which shows the home page of senna to a visitor, in its own program
```

Renvoie : list of str (\[\] if the folder of the home page does not exist)

#### `get_window_environment` *(statique)*

```python
get_window_environment(pixelRatio: float)
```

```text
get the environment of the program which shows a window to a visitor: no screen, and letters as precise as the screen of the visitor
(the first values are kept in WEB_ENVIRONMENT_VARIABLE: an application started from this window must appear on the real screen, see restore_environment)
```

Renvoie : dict

#### `restore_environment` *(statique)*

```python
restore_environment()
```

```text
method used by the program of a visitor when its window is created: the programs that it starts receive the first environment, see get_window_environment
```

Renvoie : bool (False if there is nothing to restore)

#### `create_password` *(statique)*

```python
create_password()
```

```text
create a password by chance, easy to write on a phone (example: 3f2a-91bc-04d7-e85c)
```

Renvoie : str

#### `create_password_record` *(statique)*

```python
create_password_record(password: str)
```

```text
get what must be kept in a file for recognize a password: the password itself is never written
```

Renvoie : dict ({} if the password is not conform)

#### `calculate_fingerprint` *(statique)*

```python
calculate_fingerprint(password: str, salt: bytes)
```

```text
method used by the tool for calculate the fingerprint of a password
```

Renvoie : bytes

#### `write_private_file` *(statique)*

```python
write_private_file(filePath: str, content: bytes)
```

```text
write a file that only the user can read
```

Renvoie : bool

#### `create_certificate` *(statique)*

```python
create_certificate(filePath: str, address: str)
```

```text
create the certificate of the https, with its key, in a file that only the user can read
(the browser warns the first time: nobody else guarantees this certificate)
```

Renvoie : bool

#### `read_message` *(statique)*

```python
read_message(text)
```

```text
read a message of a browser: a dict in json
```

Renvoie : dict ({} if the message is not conform)

#### `read_number` *(statique)*

```python
read_number(value, minimum, maximum)
```

```text
read a number given by a browser, always kept between two limits
```

Renvoie : float (minimum if the value is not a number)

#### `read_visitor_size` *(statique)*

```python
read_visitor_size(message: dict)
```

```text
read the size of the screen of a visitor: a false value can not fill the memory of the computer
```

Renvoie : dict (width and height: int, pixelRatio: float)

#### `read_window_message` *(statique)*

```python
read_window_message(message: dict)
```

```text
read a message that a browser sends to its window: only the awaited messages and values are kept
    - seen: the browser showed a picture
    - size: the size of the screen changed
    - touch: a finger touches the window
    - text: the user writes in a field
    - back: the user closes the application and comes back to the home page
```

Renvoie : dict ({} if the message is not conform)

#### `send_to_program` *(statique)*

```python
send_to_program(outputFile, content: bytes)
```

```text
send a message to the other program: its size, then its content
```

Renvoie : bool (False if the other program is ended)

#### `receive_from_program` *(statique)*

```python
receive_from_program(inputFile)
```

```text
read a message of the other program: it waits the message
```

Renvoie : bytes (None if the other program is ended, or if the message is not conform)

#### `create_server` *(statique)*

```python
create_server(visitorMethod, requestMethod, address: str, port: int, certificatePath: str = '')
```

```text
wait the browsers on a port of the computer
    - visitorMethod: method which receives the link of each visitor, in its own thread
    - requestMethod: method which answers before the opening of the link (example: gives the page)
    - certificatePath: certificate of the https ("" for http: only for the computer itself)
```

Renvoie : Server of websockets, its method serve\_forever waits the browsers (None if websockets is not installed, or if the computer refuses)

#### `create_page_answer` *(statique)*

```python
create_page_answer(content: bytes)
```

```text
give the page to the browser: another web site can not show it in its own page, nor add a code in it
```

Renvoie : Response of websockets (None if websockets is not installed)

## WidgetClient

Fichier : [`classes/applications/widgets/widgetClient.py`](../../../classes/applications/widgets/widgetClient.py) · Hérite de : `WidgetLink`

```text
end of the link which is in the home page: it receives the widget of an application:

    example of use:
        client = WidgetClient(applicationDirectory="applications/music", readOnly=False)
        client.start()
        client.get_description()                   {} as long as the application is stopped, or if it has no widget
        client.send_change(["volume"], 50)         the user moved the element "volume"

    if the application stops then starts again, the client finds it again by itself
```

**Méthodes ajoutées par cette classe**

#### `get_description`

```python
get_description()
```

```text
get the last description of the widget given by the application
```

Renvoie : dict ({} if the application is stopped, or if it has no widget)

#### `send_change`

```python
send_change(path: list, value)
```

```text
ask to give a value to an element of the application
(path: names of the containers, then name of the element)
```

Renvoie : bool (False if the application is not connected)

#### `read_address`

```python
read_address()
```

```text
read the address and the key written by the application
```

Renvoie : dict ({} if the application is stopped, or if it has no widget)

#### `follow`

```python
follow(connection, stopRequest: Event)
```

```text
receive the descriptions and send the changes, until one of the two programs ends
```

Renvoie : None (OSError or EOFError at the end of the application)

**Méthodes de ses mères réécrites par cette classe** : `run`

## WidgetServer

Fichier : [`classes/applications/widgets/widgetServer.py`](../../../classes/applications/widgets/widgetServer.py) · Hérite de : `WidgetLink`

```text
end of the link which is in the program of the application: it gives the widget to the home page:

    the application does not use it directly: senna creates it if create_widget gives a container, see Application
```

**Méthodes ajoutées par cette classe**

#### `set_widget`

```python
set_widget(widget: GraphicContainer)
```

```text
choose the container given to the home page
```

Renvoie : bool (False if the class is locked or if the value is not a container)

#### `set_change_method`

```python
set_change_method(changeMethod)
```

```text
choose the method which receives the changes of the user: the element, and its new value
(without method, the server gives directly the value to the element)
```

Renvoie : bool (False if the value is not a method)

#### `find_element`

```python
find_element(path: list)
```

```text
find the element touched by the user
(path: names of the containers, then name of the element)
```

Renvoie : GraphicInput (None if the element does not exist anymore)

#### `receive_change`

```python
receive_change(message: dict)
```

```text
give a change of the user to the element of the application
```

Renvoie : bool (False if the element is unknown or if the user can not touch it)

#### `create_listener`

```python
create_listener()
```

```text
wait the home page on a free port of the computer, and write the address in the data folder
```

Renvoie : Listener (OSError if the computer refuses, or if the file can not be written)

#### `serve_home`

```python
serve_home(connection, stopRequest: Event)
```

```text
work of the thread of a home page, until one of the two programs ends
```

Renvoie : None

#### `refuse_start`

```python
refuse_start(error: OSError)
```

```text
method called when the link can not be created: the errorMethod of QtTool receives the error, the application continues without widget
```

Renvoie : None

#### `serve`

```python
serve(connection, stopRequest: Event)
```

```text
give the widget to a home page and receive its changes, until one of the two programs ends
```

Renvoie : None (OSError or EOFError at the end of the home page)

#### `get_state`

```python
get_state(element)
```

```text
know quickly if an element changed, or one of those that it contains
```

Renvoie : list

**Méthodes de ses mères réécrites par cette classe** : `wake`, `run`

## ApplicationProcess

Fichier : [`classes/utils/processes/applicationProcess.py`](../../../classes/utils/processes/applicationProcess.py) · Hérite de : `SennaProcess`

```text
class contained all informations of the program which executes an application, searched with the ProcessTool:

    (created by the class Application, a ProcessMonitor can watch it like any other process)

    differences with SennaProcess:
        start and restart: refused if the exact content of the application is not authorized by the user, even when a monitor asks it
        stop: the application is asked to stop with a file, it works on all the systems, and its on_stop method is executed
        refresh: the program is found again if it was started before the last start of senna
```

**Méthodes ajoutées par cette classe**

#### `get_application_state`

```python
get_application_state()
```

```text
get the state of the application at the last refresh
(the exit code of a program started before the last start of senna is unknown: the file written by the application tells if its end was normal)
```

Renvoie : str (one of APPLICATION\_STATES)

#### `prepare_start`

```python
prepare_start()
```

```text
method used by start and restart for check the authorization, and create the command from the authorized content
```

Renvoie : bool

#### `finish_stop`

```python
finish_stop(isStopped: bool, processIdentity: str)
```

```text
method used by stop and kill for remember that the end of the program was asked, and remove its files
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `refresh`, `start`, `stop`, `kill`, `restart`

## HomeApplication

Fichier : [`classes/applications/homeApplication.py`](../../../classes/applications/homeApplication.py) · Hérite de : `GraphicApplication`

```text
home page of senna, like the one of a phone: applications, widgets, mods and settings

    the user opens it with homeLauncher.py

    pages:
        home: clock, unread notifications, widgets chosen by the user, applications which wait for an authorization
        applications: icons of the applications, a folder dropped on the window is copied in ~/.senna/applications
        application: author, version and state of one application, authorization, start and stop
        notifications, notification: messages of the applications and of the scenarios, for the SuperUser and the Admin
        widgets: choice of the widgets of the first page
        mods: mods of the home page (~/.senna/home/data/mods)
        settings: full screen, side bar, main color
        login: name and password, the other pages are hidden before it
        account: password and logout of the connected user
        users, user: management of the accounts, only for an administrator

    rights (see UserRightManager): by default, everybody uses the widgets, a SuperUser starts the applications, an Admin adds and authorizes them

    nothing dropped by the user is executed before his authorization, and each application stays in its own program
    the choices of the user are in data/home.json: they come back at the next start

    for another home page: write a daughter, and write again create_home_page, get_text...
```

**Méthodes ajoutées par cette classe**

#### `launch_home` *(statique)*

```python
launch_home(homeDirectory: str = '')
```

```text
method used by homeLauncher.py for open the home page until its closing
(homeDirectory: "" for the folder .senna/home of the user)
```

Renvoie : int (exit code of the program)

#### `create_home` *(statique)*

```python
create_home(homeDirectory: str)
```

```text
create the home page and its data folder
```

Renvoie : HomeApplication

#### `get_user_path` *(statique)*

```python
get_user_path(name: str)
```

```text
get the path of a folder of senna in the folder of the user
```

Renvoie : str

#### `get_text`

```python
get_text(name: str, *values)
```

```text
get a text shown to the user, a daughter can write it again (example: other language)
(values: put in place of the {} of the text)
```

Renvoie : str

#### `get_date_text`

```python
get_date_text(date: datetime)
```

```text
write a date for the user (example: Mardi 29 décembre)
```

Renvoie : str

#### `get_choices`

```python
get_choices()
```

```text
get the choices of the user, read in the data folder the first time
(a value which is not conform is replaced by the first value)
```

Renvoie : dict (see HOME\_CHOICES)

#### `set_choice`

```python
set_choice(name: str, value)
```

```text
keep a choice of the user for the next start
```

Renvoie : bool (False if the file can not be written: the choice is kept until the end of the program)

#### `get_choices_path`

```python
get_choices_path()
```

```text
get the file which keeps the choices of the user: each visitor of the network has its own file, the one of the screen never changes
(the name of the file is a fingerprint: a user can choose any character for its name)
```

Renvoie : str

#### `read_choices`

```python
read_choices()
```

```text
read the choices written in the file, a visitor starts with the ones of the screen
```

Renvoie : dict ({} if there is no file, or if it is not conform)

#### `is_in_browser`

```python
is_in_browser()
```

```text
know if this home page is shown to a visitor of the network, not on the screen of the computer
```

Renvoie : bool

#### `ask_server`

```python
ask_server(request: dict)
```

```text
ask something to the server which shows this home page in a browser, see answer_window of the WebServer
```

Renvoie : bool (False if the home page is on the screen, or if the server is ended)

#### `create_monitor`

```python
create_monitor()
```

```text
create the monitor of the applications of the user: it starts them and starts again those which crash
```

Renvoie : ApplicationMonitor

#### `get_applications_directory`

```python
get_applications_directory()
```

```text
get the folder of the applications of the user
```

Renvoie : str

#### `listen_drop`

```python
listen_drop()
```

```text
receive the folders dropped on the window
```

Renvoie : None

#### `show_page`

```python
show_page(name: str)
```

```text
show a page with its last values
```

Renvoie : None

#### `on_page_change`

```python
on_page_change()
```

```text
method called when the page or the side bar changes: the choice of the user is kept
```

Renvoie : None

#### `ask_refresh`

```python
ask_refresh()
```

```text
method used by the buttons and by the threads for show the changes: a button is never removed during its own touch
```

Renvoie : None

#### `refresh_page`

```python
refresh_page(page: str)
```

```text
create again the page shown, if one of its values changed
```

Renvoie : None

#### `get_page_methods`

```python
get_page_methods()
```

```text
get the method which creates each page
```

Renvoie : dict ({name of the page: method})

#### `get_page_state`

```python
get_page_state(page: str)
```

```text
know if a page must be created again: all the values that it shows
```

Renvoie : list

#### `create`

```python
create(className: str, name: str, **values)
```

```text
create an element which can be modified, replaced or not by a mod
```

Renvoie : GraphicElement

#### `create_list`

```python
create_list(name: str, **values)
```

```text
create a card with one element by line: it takes more place if it has a lot of lines
```

Renvoie : ElementGrid

#### `create_button`

```python
create_button(name: str, text: str, method, **values)
```

```text
create a button and choose its method
```

Renvoie : Button

#### `create_switch`

```python
create_switch(name: str, text: str, isOn: bool, method)
```

```text
create a switch and choose its method
```

Renvoie : SwitchButton

#### `create_home_page`

```python
create_home_page()
```

```text
create the first page: the clock, the widgets, then the applications which wait for an authorization
```

Renvoie : None

#### `update_clock`

```python
update_clock()
```

```text
show the time, drawn again only if the text changed
```

Renvoie : None

#### `get_reader_name`

```python
get_reader_name()
```

```text
get the name of the person in front of the screen: each account has its own unread notifications
(without account, everybody shares the same name)
```

Renvoie : str

#### `get_shown_notifications`

```python
get_shown_notifications()
```

```text
get the notifications that this person can see, the newest first: none without the right to see them
```

Renvoie : list(Notification)

#### `get_unread_notifications`

```python
get_unread_notifications()
```

```text
get the notifications that this person has not read, the newest first
```

Renvoie : list(Notification)

#### `update_notifications_count`

```python
update_notifications_count()
```

```text
write the number of unread notifications under their icon in the side bar, visible from all the pages
```

Renvoie : None

#### `get_notification_date`

```python
get_notification_date(notification: Notification)
```

```text
write the date of a notification: the hour, with the day if it is not today
```

Renvoie : str

#### `create_notification_banner`

```python
create_notification_banner(notification: Notification)
```

```text
create the banner of a notification: the color of its level if it is unread, a quiet color after
(a touch shows its complete text)
```

Renvoie : Banner

#### `create_notifications_page`

```python
create_notifications_page()
```

```text
create the page of the notifications, the newest first
```

Renvoie : None

#### `show_notification`

```python
show_notification(notificationUuid: str)
```

```text
show a notification: the person in front of the screen has read it
```

Renvoie : None

#### `create_notification_page`

```python
create_notification_page()
```

```text
create the page of a notification: its complete text, its sender, its date
```

Renvoie : None

#### `get_shown_widgets`

```python
get_shown_widgets()
```

```text
get the widgets of the first page: chosen by the user, and whose application is authorized
```

Renvoie : list of str (names of the applications)

#### `refresh_clients`

```python
refresh_clients()
```

```text
connect the home page to the applications whose widget is shown, and leave the others
```

Renvoie : None

#### `refresh_widgets`

```python
refresh_widgets()
```

```text
method called several times by second for show the last values of the widgets, if they are visible
```

Renvoie : None

#### `touch_waiting_widget`

```python
touch_waiting_widget(card)
```

```text
method called when the user touches the card of a stopped application: it is started
```

Renvoie : None

#### `create_widgets_page`

```python
create_widgets_page()
```

```text
create the page where the user chooses the widgets of the first page
```

Renvoie : None

#### `create_widget_switch`

```python
create_widget_switch(name: str, text: str)
```

```text
create the switch which shows or hides the widget of an application
```

Renvoie : SwitchButton

#### `show_widget`

```python
show_widget(name: str, isShown: bool)
```

```text
add the widget of an application to the first page, or remove it
```

Renvoie : None

#### `get_applications_names`

```python
get_applications_names()
```

```text
get the applications in the order of the alphabet
```

Renvoie : list of str

#### `get_new_applications`

```python
get_new_applications()
```

```text
get the applications that the user must look at: new, or modified
```

Renvoie : list of str

#### `get_application_state`

```python
get_application_state(name: str)
```

```text
get the state of an application at the last check of the monitor
```

Renvoie : str (running, waiting, crashed, stopped or unauthorized: names of texts of HOME\_TEXTS, "" if the application is unknown)

#### `create_applications_page`

```python
create_applications_page()
```

```text
create the page of the icons, with the place where the user drops a folder
```

Renvoie : None

#### `create_application_icon`

```python
create_application_icon(name: str)
```

```text
create the icon of an application: its picture, or the first letter of its name
(a short touch opens it, a long touch shows its informations)
```

Renvoie : IconButton

#### `create_add_button`

```python
create_add_button(name: str)
```

```text
create the button which asks a folder to the user
```

Renvoie : IconButton

#### `create_drop_banner`

```python
create_drop_banner(name: str, title: str)
```

```text
create the place where the user drops a folder: it shows the result of the last one
```

Renvoie : Banner

#### `open_application`

```python
open_application(name: str)
```

```text
method called when the user touches an icon: a stopped application is started, the informations of the others are shown
(in a browser, an authorized application is opened in this browser, even if it is in progress on the computer)
```

Renvoie : None

#### `show_application`

```python
show_application(name: str)
```

```text
show the informations of an application
```

Renvoie : None

#### `create_application_page`

```python
create_application_page()
```

```text
create the page of an application: its author, its state, and what the user can do
```

Renvoie : None

#### `add_texts`

```python
add_texts(card, name: str, texts: list, longText: str, linesCount: int = 6)
```

```text
add lines of text to a card, then a long text cut in short lines
```

Renvoie : None

#### `can_add_folders`

```python
can_add_folders()
```

```text
know if the user can add an application or a mod: an administrator, on the screen of the computer
(a folder of this computer is never shown to a visitor of the network)
```

Renvoie : bool

#### `choose_folder`

```python
choose_folder()
```

```text
ask to the user the folder of an application or of a mod
```

Renvoie : None

#### `import_dropped_folders`

```python
import_dropped_folders(paths: list)
```

```text
method called when the user drops folders on the window: the copy can be long, a thread does it
```

Renvoie : None

#### `import_folders`

```python
import_folders(paths: list)
```

```text
add several folders
```

Renvoie : bool (False if one of them is refused)

#### `import_folder`

```python
import_folder(path: str)
```

```text
copy the folder of an application or of a mod in the folder of the user
(nothing is executed: the user must authorize it after, and an old folder is never replaced)
```

Renvoie : bool (False if the folder is refused, a message tells why)

#### `show_message`

```python
show_message(title: str, text: str, name: str, level: str)
```

```text
tell a result to the user, during HOME_MESSAGE_DURATION
(title, text: names in HOME_TEXTS)
```

Renvoie : None

#### `create_mods_page`

```python
create_mods_page()
```

```text
create the page of the mods of the home page
```

Renvoie : None

#### `authorize_mod`

```python
authorize_mod(name: str, modChecksum: str, isAuthorized: bool)
```

```text
method called when the user touches the switch of a mod: it is enabled at the next start of the home page
```

Renvoie : None

#### `create_settings_page`

```python
create_settings_page()
```

```text
create the page of the settings
```

Renvoie : None

#### `create_colors_card`

```python
create_colors_card()
```

```text
create the card where the administrator chooses the main color
```

Renvoie : Card

#### `set_full_screen`

```python
set_full_screen(isFullScreen: bool)
```

```text
method called when the user changes the size of the window: the choice is kept
```

Renvoie : None

#### `set_side_bar`

```python
set_side_bar(isVisible: bool)
```

```text
method called when the user shows or hides the side bar in the settings
```

Renvoie : None

#### `set_accent_color`

```python
set_accent_color(color: str)
```

```text
change the main color of all the graphic applications: only this value changes in the theme of the user
(the other applications take it at their next start)
```

Renvoie : bool (False if the file of the user is not conform: it is never replaced)

#### `is_login_needed`

```python
is_login_needed()
```

```text
know if the login page must hide the others
```

Renvoie : bool

#### `has_house_password`

```python
has_house_password()
```

```text
know if the visitor entered with the password of the house: there are no accounts, see get_user_identifier of the WebApplication
```

Renvoie : bool

#### `execute_with_right`

```python
execute_with_right(rightName: str, method, *values)
```

```text
method used by the buttons for execute in a thread a work which needs a right: checked again, it can have been removed since the creation of the page
```

Renvoie : None

#### `load_session`

```python
load_session()
```

```text
method used at the start for find again the user who wanted to stay connected
```

Renvoie : None

#### `check_user_session`

```python
check_user_session()
```

```text
follow the account of the connected user: closed session, new category...
```

Renvoie : None

#### `watch_user_session`

```python
watch_user_session()
```

```text
method called regularly: a thread checks the session, the answer can come from another computer
```

Renvoie : None

#### `end_session_check`

```python
end_session_check()
```

```text
method executed by the thread of watch_user_session
```

Renvoie : None

#### `set_user_session`

```python
set_user_session(session: UserSession, stayConnected: bool)
```

```text
show the home page to a user who has just logged in
```

Renvoie : None

#### `forget_session`

```python
forget_session()
```

```text
show the login page: nobody is connected anymore
```

Renvoie : None

#### `show_allowed_page`

```python
show_allowed_page()
```

```text
show the login page if nobody is connected, and leave it after the login
```

Renvoie : None

#### `get_field_text`

```python
get_field_text(name: str, isPassword: bool = False)
```

```text
read a field of the page shown, a password is erased from the screen at the same time
```

Renvoie : str

#### `show_account_message`

```python
show_account_message(title: str, text: str, level: str, *values)
```

```text
tell a result on the pages of the accounts: it stays until the next one, a page is never created again while the user writes
```

Renvoie : None

#### `add_account_message`

```python
add_account_message(page: str)
```

```text
add the last result to a page of the accounts
```

Renvoie : None

#### `create_login_page`

```python
create_login_page()
```

```text
create the page which asks the name and the password, or creates the first administrator
```

Renvoie : None

#### `add_first_user`

```python
add_first_user(card: GraphicElement)
```

```text
propose the first account: the user of the computer with its password, or a name and a password chosen for senna
```

Renvoie : None

#### `choose_first_user`

```python
choose_first_user()
```

```text
choose a password for senna, in place of the one of the computer
```

Renvoie : None

#### `ask_system_user`

```python
ask_system_user()
```

```text
method called by the button which creates the first account with the user of the computer
```

Renvoie : None

#### `create_system_user`

```python
create_system_user(password: str)
```

```text
create the first administrator with the user of the computer: the computer checks the password, then senna only keeps its own fingerprint
```

Renvoie : bool

#### `is_first_start`

```python
is_first_start()
```

```text
know if the first administrator must be created, only on the computer which keeps the accounts and on its own screen
```

Renvoie : bool

#### `ask_login`

```python
ask_login()
```

```text
method called by the button of the login page: the check of a password is slow, a thread does it
```

Renvoie : None

#### `login_user`

```python
login_user(userName: str, password: str, stayConnected: bool)
```

```text
login a user on the screen of this computer
```

Renvoie : bool

#### `ask_first_user`

```python
ask_first_user()
```

```text
method called by the button which creates the first administrator
```

Renvoie : None

#### `create_first_user`

```python
create_first_user(userName: str, password: str)
```

```text
create the first administrator, then login
```

Renvoie : bool

#### `check_new_password`

```python
check_new_password(password: str, passwordAgain: str)
```

```text
check a password written two times, a message tells what is wrong
```

Renvoie : bool

#### `execute_account_work`

```python
execute_account_work(method, *values)
```

```text
execute in a thread a work on the accounts, only one at the same time
```

Renvoie : None

#### `get_category_text`

```python
get_category_text(category: str)
```

```text
show a category of users, the one of a mod is shown with its own name
```

Renvoie : str

#### `show_account_page`

```python
show_account_page(page: str)
```

```text
show a page of the accounts, without the last message
```

Renvoie : None

#### `create_account_page`

```python
create_account_page()
```

```text
create the page of the connected user: its password, its logout
```

Renvoie : None

#### `is_manager_shown`

```python
is_manager_shown()
```

```text
know if the accounts can be managed here: by an administrator, on the computer which keeps them
```

Renvoie : bool

#### `logout_user`

```python
logout_user()
```

```text
close the session of the connected user
```

Renvoie : None

#### `ask_password_change`

```python
ask_password_change()
```

```text
method called by the button which changes the password of the connected user
```

Renvoie : None

#### `change_user_password`

```python
change_user_password(oldPassword: str, newPassword: str)
```

```text
change the password of the connected user
```

Renvoie : None

#### `create_users_page`

```python
create_users_page()
```

```text
create the page of all the accounts, only for an administrator
```

Renvoie : None

#### `ask_new_user`

```python
ask_new_user()
```

```text
method called by the button which creates an account
```

Renvoie : None

#### `create_new_user`

```python
create_new_user(userName: str, password: str)
```

```text
create an account: it is Invited, its page allows to change its category
```

Renvoie : None

#### `show_user`

```python
show_user(name: str)
```

```text
show the page of an account
```

Renvoie : None

#### `create_user_page`

```python
create_user_page()
```

```text
create the page of an account: its category, its password, its removal
```

Renvoie : None

#### `create_user_rights_page`

```python
create_user_rights_page()
```

```text
create the page of the rights of an account: one switch for each right, a right different from the one of its category is marked
```

Renvoie : None

#### `change_right`

```python
change_right(rightName: str, isAllowed: bool)
```

```text
method called when the administrator touches the switch of a right
```

Renvoie : None

#### `ask_user_removal`

```python
ask_user_removal()
```

```text
method called by the button which removes an account: the first touch asks a confirmation
```

Renvoie : None

#### `ask_password_reset`

```python
ask_password_reset()
```

```text
method called by the button which gives a new password to an account
```

Renvoie : None

#### `manage_user`

```python
manage_user(action: str, *values)
```

```text
change the account shown
(action: name of the method of UserManager)
```

Renvoie : None

#### `change_user`

```python
change_user(action: str, userName: str, *values)
```

```text
method executed by the thread of manage_user
```

Renvoie : None

#### `execute_in_thread`

```python
execute_in_thread(method, *values)
```

```text
a work which can be long (start, stop, copy): the window continues, and shows the result at the end
```

Renvoie : None

**Méthodes de ses mères réécrites par cette classe** : `create_window`, `create_content`, `on_stop`, `refresh`, `create_notification_manager`, `on_visitor_return`, `create_user_identifier`, `get_right_user`
