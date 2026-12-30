# Référence : Programmes

> Page générée par [`docs/generateReference.py`](https://github.com/tetrew88/senna/blob/master/docs/generateReference.py) : ne pas la modifier à la main.

[Sommaire de la référence](../README.md)

Classes de cette page : [`Process`](#process) · [`ExternalProcess`](#externalprocess) · [`ProcessTool`](#processtool) · [`SennaProcess`](#sennaprocess) · [`MainProcess`](#mainprocess)

## Process

Fichier : [`classes/utils/processes/process.py`](../../../classes/utils/processes/process.py) · Hérite de : `MainClass`

```text
class contained all informations of a program of the computer, searched and manipulated with the ProcessTool:
    daughters, they allow to see easily who started a program (see find_senna_processes and find_external_processes of the ProcessTool):
        SennaProcess: a program started by senna
            MainProcess: the program which executes senna
        ExternalProcess: another program, started by the system or by the user
```

**Paramètres de création ajoutés par cette classe**

- `processPid: int = -1`
- `processCommand: list = None`
- `processDirectory: str = ''`
- `includeProcessorUsage: bool = False`

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `processPid` | oui | number of the process, UNKNOWN\_PROCESS\_PID (-1) if the program is not started (int) |
| `processCommand` | oui | command used for start the program: the program, then each of its arguments (\[\] if it is unknown), it is never in to\_dict, in the events or in the text of the class: an argument can contain a password (list(str)) |
| `processDirectory` | oui | folder where the program is started (command known), or folder where it works (command unknown) (str) |
| `includeProcessorUsage` | oui | allow to know if the usage of the processor is measured at the next search, the measure is a little long (bool) |
| `processIdentity` | non | text which recognizes the program: another program which received the same number does not have the same identity (str) |
| `processName` | non | name of the program (str) |
| `processStatus` | non | status of the program given by the computer, "" if it is not in progress (str) |
| `processUser` | non | name of the user who started the program (str) |
| `processProgramPath` | non | path of the file of the program (str) |
| `processIsRunning` | non | allow to know if the program is in progress (bool) |
| `processIsProtected` | non | allow to know if the program must never be stopped: senna itself or the operating system (bool) |
| `processMemoryUsage` | non | memory (RAM) used by the program in bytes, -1 if it is unknown (int) |
| `processProcessorUsage` | non | usage of the processor in percentage of one thread, -1.0 if it is not measured (float) |
| `processParentPid` | non | number of the process which started the program, UNKNOWN\_PROCESS\_PID if it is unknown (int) |
| `processChildrenPids` | non | numbers of the processes started by the program (list(int)) |
| `processExitCode` | non | code given by the program when it ended, 0 if all is good, None if it is unknown (int or None) |
| `processStartDatetime` | non | datetime of the start of the program, in UTC (datetime or None) |
| `processStartDatetimeIsoFormat` | non | iso text in UTC, "" if the start is unknown (str) |

**Méthodes ajoutées par cette classe**

#### `get_kept_informations_names` *(statique)*

```python
get_kept_informations_names()
```

```text
get the names of the informations which are kept when the program ends: they allow to know which program it was
(written again by a daughter or a mod which has other informations)
```

Renvoie : list(str)

#### `search_process_informations` *(statique)*

```python
search_process_informations(processPid: int, processIdentity: str = '', includeProcessorUsage: bool = False)
```

```text
search all the informations of a program on the computer with the ProcessTool
(with an identity, another program which received the same number is not accepted)
```

Renvoie : dict

#### `get_command_name`

```python
get_command_name()
```

```text
get the name of the program written in the command
```

Renvoie : str ("" if the command is unknown)

#### `restore_process_informations`

```python
restore_process_informations(data: dict)
```

```text
set the informations of the program from a dict, without search on the computer
```

Renvoie : bool

#### `search_and_restore_informations`

```python
search_and_restore_informations(processPid: int, processIdentity: str = '')
```

```text
search the informations of a program on the computer and set them in the class
```

Renvoie : bool

#### `refresh`

```python
refresh()
```

```text
search again the informations of the program on the computer
```

Renvoie : bool (True if the search was done, processIsRunning allow to know if the program is in progress)

#### `start`

```python
start()
```

```text
start the program with its command
(a program which ends just after its start gives True: processIsRunning and processExitCode allow to know it)
```

Renvoie : bool (False if the program is already in progress or if it can not be started)

#### `stop`

```python
stop(timeout: float = 10, forceStop: bool = False)
```

```text
ask to the program to stop, see stop_process of the ProcessTool
(forceStop: True for kill the program if it does not stop by itself)
```

Renvoie : bool (True if the program is ended by the method)

#### `kill`

```python
kill(timeout: float = 10)
```

```text
stop immediately the program, it can not save its work
```

Renvoie : bool (True if the program is ended by the method)

#### `restart`

```python
restart(timeout: float = 10, forceStop: bool = False)
```

```text
stop the program and start it again
    - with a command: a program which is already ended is only started
    - without command: the command is read on the computer, the program must be in progress
(the program is not stopped if it can not be started again)
```

Renvoie : bool (True if the program is started again)

#### `suspend`

```python
suspend()
```

```text
suspend the program: it stays in memory but it does nothing until resume
```

Renvoie : bool (True if the program is suspended)

#### `resume`

```python
resume()
```

```text
resume the suspended program
```

Renvoie : bool (True if the program works again, False if it was not suspended)

#### `wait`

```python
wait(timeout: float = None)
```

```text
wait for the end of the program: senna does nothing else during this time
(timeout: maximum duration in seconds, None for wait without limit)
```

Renvoie : bool (True if the program is ended)

**Méthodes de ses mères réécrites par cette classe** : `get_restored_attributes_names`, `restore_informations`, `update`, `to_dict`, `from_dict`, `clone`

## ExternalProcess

Fichier : [`classes/utils/processes/externalProcess.py`](../../../classes/utils/processes/externalProcess.py) · Hérite de : `Process`

```text
class contained all informations of a program which was not started by senna, searched with the ProcessTool:

    (it was started by the system or by the user, or by senna before the mark of the ProcessTool existed)
    (it can be stopped, suspended... like a Process, but never started: a program started by senna is a SennaProcess)

    example:
        for pid in ProcessTool.find_external_processes():
            print(ExternalProcess(processPid=pid).processName)
```

**Méthodes de ses mères réécrites par cette classe** : `start`, `restart`

## ProcessTool

Fichier : [`classes/tools/processTools/processTool.py`](../../../classes/tools/processTools/processTool.py) · Hérite de : `Tool`

```text
class contained all basic information/functionality of a process tool:
```

**Méthodes ajoutées par cette classe**

#### `process_exists` *(statique)*

```python
process_exists(pid: int, processIdentity: str = '')
```

```text
check if a program is in progress on the computer
(a program which is ended but still in the list of Linux or macOS, a "zombie", does not exist anymore)
```

Renvoie : bool

#### `find_process` *(statique)*

```python
find_process(pid: int, processIdentity: str = '')
```

```text
find a process of the computer
(the computer gives the number of an ended program to a new one: with an identity, the new program is never taken for the old one)
```

Renvoie : psutil.Process (None if the process is not found, or if it is another program)

#### `find_processes_by_name` *(statique)*

```python
find_processes_by_name(processName: str)
```

```text
find the programs which have a name
(the case is ignored, and ".exe" can be forgotten: "python" finds "python.exe" on Windows)
```

Renvoie : list of int (sorted numbers of the processes, \[\] if nothing is found)

#### `find_processes_by_command` *(statique)*

```python
find_processes_by_command(command: list, directory: str = '')
```

```text
find the programs already started with a command, in the same way as start_process
    - only the programs of the current user are given: another user can have its own copy of the program
    - the folder where the program works must be the same: "main.py" is another program in another folder
    - the children of a program found are not given: some programs start copies of themselves

(a program which changes its folder or its command after its start is not found)
```

Renvoie : list of int (sorted numbers of the processes, \[\] if nothing is found)

#### `find_senna_processes` *(statique)*

```python
find_senna_processes()
```

```text
find the programs started by senna, the current program included
(SennaProcess gives the informations of each program: [SennaProcess(processPid=pid) for pid in ProcessTool.find_senna_processes()])
```

Renvoie : list of int (sorted numbers of the processes)

#### `find_external_processes` *(statique)*

```python
find_external_processes()
```

```text
find the programs which were not started by senna: started by the system or by the user
(ExternalProcess gives the informations of each program: [ExternalProcess(processPid=pid) for pid in ProcessTool.find_external_processes()])
```

Renvoie : list of int (sorted numbers of the processes)

#### `find_program` *(statique)*

```python
find_program(programName: str, directory: str = '')
```

```text
find the file of a program, like the terminal does
    - a name ("python") is searched in the folders of the programs of the computer (PATH)
    - a path ("tools/program") is searched from the directory

(a program is never searched by its name in the current folder: a false program could be there)
```

Renvoie : str (absolute path, "" if the program is not found)

#### `get_processes` *(statique)*

```python
get_processes()
```

```text
get all the programs in progress on the computer
```

Renvoie : list of int (sorted numbers of the processes, \[\] if the computer refuses to give them)

#### `get_current_process_pid` *(statique)*

```python
get_current_process_pid()
```

```text
get the number of the process which executes senna
```

Renvoie : int

#### `get_senna_program_name` *(statique)*

```python
get_senna_program_name()
```

```text
get the name of the current program, written in the mark of the programs that it starts
    - the name chosen with set_senna_program_name
    - or the name of its file: "server.py" gives "server", "homeAutomationServer/main.py" gives "homeAutomationServer"
```

Renvoie : str (BASIC\_PROGRAM\_NAME if the name can not be deduced)

#### `get_python_path` *(statique)*

```python
get_python_path()
```

```text
get the path of the python which executes senna
(used for start another python program in the same way on all the systems: [ProcessTool.get_python_path(), "main.py"])
```

Renvoie : str ("" if the path is unknown)

#### `get_real_python_path` *(statique)*

```python
get_real_python_path(programPath: str)
```

```text
method used by start_process for get the real python of a virtual environment of Windows
    - the python.exe of a virtual environment only starts another python.exe, the real one: the program would have two processes
    - when only the first one is stopped, the real one can continue alone: start_process starts it directly
```

Renvoie : str ("" if the program can be started directly: other program, other system, or no virtual environment)

#### `get_script_interpreter` *(statique)*

```python
get_script_interpreter(programPath: str)
```

```text
get the name of the program which executes a script, written on its first line on Linux and macOS
(example: "#!/usr/bin/env python3" and "#!/usr/bin/python3 -u" give "python3")
```

Renvoie : str ("" if the file is not a script, or if it can not be read)

#### `get_process_identity` *(statique)*

```python
get_process_identity(pid: int)
```

```text
get a text which recognizes a process: two programs which had the same number do not have the same identity
    - on Linux: last start of the computer and position of the start of the program since it
      (it does not change when the hour of the computer is corrected, a Raspberry Pi without clock corrects it after each start)
    - on the other systems: datetime of the start of the program
```

Renvoie : str ("" if the process is not found)

#### `read_process_value` *(statique)*

```python
read_process_value(pid: int, processIdentity: str, valueName: str, defaultValue)
```

```text
method used by the get methods for read a value of a process with psutil
```

Renvoie : value (defaultValue if the process is not found or if the computer refuses to give the value)

#### `get_process_name` *(statique)*

```python
get_process_name(pid: int, processIdentity: str = '')
```

```text
get the name of the program ("python3", "python.exe" on Windows)
```

Renvoie : str ("" if the name is unknown)

#### `get_process_status` *(statique)*

```python
get_process_status(pid: int, processIdentity: str = '')
```

```text
get the status of the program ("running", "sleeping", "stopped"...)
```

Renvoie : str ("" if the status is unknown)

#### `get_process_user` *(statique)*

```python
get_process_user(pid: int, processIdentity: str = '')
```

```text
get the name of the user who started the program
```

Renvoie : str ("" if the user is unknown)

#### `get_process_program_path` *(statique)*

```python
get_process_program_path(pid: int, processIdentity: str = '')
```

```text
get the path of the file of the program
```

Renvoie : str ("" if the path is unknown)

#### `get_process_directory` *(statique)*

```python
get_process_directory(pid: int, processIdentity: str = '')
```

```text
get the folder where the program works
```

Renvoie : str ("" if the folder is unknown)

#### `get_process_command` *(statique)*

```python
get_process_command(pid: int, processIdentity: str = '')
```

```text
get the command which started the program
(its arguments can contain a password: never write it in an event, an error or a log)
```

Renvoie : list of str (\[\] if the command is unknown)

#### `get_process_start_datetime` *(statique)*

```python
get_process_start_datetime(pid: int, processIdentity: str = '')
```

```text
get the datetime of the start of the program, in UTC
```

Renvoie : datetime (None if the start is unknown)

#### `get_process_memory_usage` *(statique)*

```python
get_process_memory_usage(pid: int, processIdentity: str = '')
```

```text
get the memory (RAM) used by the program, in bytes
```

Renvoie : int (-1 if the memory is unknown)

#### `get_process_processor_usage` *(statique)*

```python
get_process_processor_usage(pid: int, processIdentity: str = '')
```

```text
get the usage of the processor by the program, in percentage of one thread of the processor
(200.0: the program uses two threads completely, the method waits during the measure: PROCESSOR_MEASURE_DURATION)
```

Renvoie : float (-1.0 if the usage is unknown)

#### `get_process_parent` *(statique)*

```python
get_process_parent(pid: int, processIdentity: str = '')
```

```text
get the number of the process which started the program
```

Renvoie : int (UNKNOWN\_PROCESS\_PID if the parent is unknown or ended)

#### `get_process_children` *(statique)*

```python
get_process_children(pid: int, processIdentity: str = '')
```

```text
get the numbers of the processes started by the program
```

Renvoie : list of int (sorted, \[\] if the program has no child)

#### `get_process_exit_code` *(statique)*

```python
get_process_exit_code(pid: int, processIdentity: str = '')
```

```text
get the code given by a program when it ended: 0 if all is good, another number if it failed
(on Linux and macOS, a program stopped by a signal has a negative code: -9 if it was killed)
```

Renvoie : int (None if the program is in progress, or if it was not started by the tool)

#### `get_senna_process_mark` *(statique)*

```python
get_senna_process_mark(pid: int, processIdentity: str = '')
```

```text
get the mark written by start_process in a program
    - a program started by the current program: its mark is in memory, even if the program is ended
    - another program: its mark is read in its environment
(the environment can contain passwords: only the mark is kept)
```

Renvoie : str ("" if the program has no mark, or if the computer refuses to give it)

#### `get_senna_process_starter` *(statique)*

```python
get_senna_process_starter(pid: int, processIdentity: str = '')
```

```text
get the name of the program of senna which started a program
```

Renvoie : str ("" if it was not started by senna)

#### `get_process_informations` *(statique)*

```python
get_process_informations(pid: int, processIdentity: str = '', includeProcessorUsage: bool = False)
```

```text
get all the informations of the program in one time
(the command is not given: its arguments can contain a password)
```

Renvoie : dict ({} if the program is not in progress)

#### `is_process_suspended` *(statique)*

```python
is_process_suspended(pid: int, processIdentity: str = '')
```

```text
know if the program is suspended: it is in memory but it does nothing
```

Renvoie : bool

#### `is_process_protected` *(statique)*

```python
is_process_protected(pid: int)
```

```text
know if the program must never be stopped or suspended: senna itself and the heart of the operating system
(a program whose name is unknown is protected: it is never stopped by mistake)
```

Renvoie : bool (False if the process is not found)

#### `is_senna_process` *(statique)*

```python
is_senna_process(pid: int, processIdentity: str = '')
```

```text
know if the program was started by senna, or if it is the current program
```

Renvoie : bool

#### `is_senna_process_child` *(statique)*

```python
is_senna_process_child(pid: int, processIdentity: str = '')
```

```text
know if the program was started by a program of senna without start_process: it received the mark of its parent
(example: a web browser started by senna starts itself many small programs)
(if its parent is ended, the program is not considered as a child anymore)
```

Renvoie : bool

#### `is_windows_script` *(statique)*

```python
is_windows_script(programPath: str)
```

```text
know if the program is a script executed by the terminal of Windows (.bat, .cmd)
(Windows ignores the spaces and the dots at the end of a name: "script.bat. " is a script too)
```

Renvoie : bool (always False on the other systems)

#### `set_senna_program_name` *(statique)*

```python
set_senna_program_name(programName: str)
```

```text
choose the name of the current program, written in the mark of the programs that it starts
(to do at the start of the program: the programs already started keep the old name)
```

Renvoie : bool (False if the name is not conform)

#### `start_process` *(statique)*

```python
start_process(command: list, directory: str = '')
```

```text
start a program: it works in the background, and it continues if senna ends
(command: ["python", "main.py"], directory: folder where the program works, "" for the current folder)
(the texts written by the program on the screen are ignored: it must have its own log)
```

Renvoie : int (number of the process, UNKNOWN\_PROCESS\_PID if the program can not be started)

#### `stop_process` *(statique)*

```python
stop_process(pid: int, processIdentity: str = '', timeout: float = 10, forceStop: bool = False)
```

```text
ask to a program to stop: it can save its work before the end
    - the method waits for the end of the program, timeout is the maximum duration in seconds
    - forceStop: True for kill the program if it does not stop by itself
    - on Windows, only the programs with a window can be asked to stop: the others need forceStop
```

Renvoie : bool (True if the program is ended)

#### `kill_process` *(statique)*

```python
kill_process(pid: int, processIdentity: str = '', timeout: float = 10)
```

```text
stop immediately a program: it can not refuse, and it can not save its work
```

Renvoie : bool (True if the program is ended)

#### `restart_process` *(statique)*

```python
restart_process(pid: int, processIdentity: str = '', timeout: float = 10, forceStop: bool = False)
```

```text
stop a program and start it again with the same command, in the same folder
    - the program is not stopped if it can not be started again (unknown command, program not found...)
    - a program of another user is refused: it would be started again with the rights of senna
```

Renvoie : int (new number of the process, UNKNOWN\_PROCESS\_PID if the program is not started again)

#### `suspend_process` *(statique)*

```python
suspend_process(pid: int, processIdentity: str = '')
```

```text
suspend a program: it stays in memory but it does nothing until resume_process
```

Renvoie : bool (True if the program is suspended)

#### `resume_process` *(statique)*

```python
resume_process(pid: int, processIdentity: str = '')
```

```text
resume a suspended program
```

Renvoie : bool (True if the program works again, False if it was not suspended)

#### `wait_process` *(statique)*

```python
wait_process(pid: int, processIdentity: str = '', timeout: float = None)
```

```text
wait for the end of a program: senna does nothing else during this time
(timeout: maximum duration in seconds, None for wait without limit)
```

Renvoie : bool (True if the program is ended or not found, False if it is still in progress after the timeout)

#### `can_process_be_stopped` *(statique)*

```python
can_process_be_stopped(pid: int, processIdentity: str = '')
```

```text
know if a program can be stopped or suspended: it is in progress and it is not protected
```

Renvoie : bool

#### `can_command_be_started` *(statique)*

```python
can_command_be_started(command: list, directory: str = '')
```

```text
know if the program of a command is found and accepted by start_process, nothing is started
```

Renvoie : bool

#### `ask_process_to_stop` *(statique)*

```python
ask_process_to_stop(pid: int, processIdentity: str = '')
```

```text
method used by stop_process for send the stop request to a program, without wait for its end
```

Renvoie : bool (True if the request is sent)

#### `change_process_suspension` *(statique)*

```python
change_process_suspension(pid: int, processIdentity: str, isSuspended: bool)
```

```text
method used by suspend_process and resume_process for change the state of a program, and wait until the computer does it
```

Renvoie : bool (True if the program has the asked state)

#### `create_senna_process_mark` *(statique)*

```python
create_senna_process_mark()
```

```text
method used by start_process for create the mark of a new program: "unique text:name of the current program"
(the special characters of the name are converted: all the systems accept the mark)
```

Renvoie : str

#### `remember_started_process` *(statique)*

```python
remember_started_process(process: Popen, mark: str = '')
```

```text
method used by start_process for keep the started program: its exit code and its mark can be read when it ends
(only the last ended programs are kept: MAX_ENDED_PROCESSES)
```

Renvoie : None

#### `get_started_process_identity` *(statique)*

```python
get_started_process_identity(pid: int)
```

```text
get the identity of a program started by the tool, even if it is already ended
```

Renvoie : str ("" if the program was not started by the tool)

#### `update_started_process` *(statique)*

```python
update_started_process(pid: int)
```

```text
method used by find_process and get_process_identity for read the end of a program started by the tool
(on Linux and macOS, an ended program stays in the list of the computer until the program which started it reads its end)
```

Renvoie : bool (True if the program was started by the tool)

## SennaProcess

Fichier : [`classes/utils/processes/sennaProcess.py`](../../../classes/utils/processes/sennaProcess.py) · Hérite de : `Process`

```text
class contained all informations of a program started by senna, searched with the ProcessTool:

    (the program is recognized by the mark written by start_process of the ProcessTool, even if senna was started again after it)
    (the mark is only an information: any program can write a false one, never use it for give a right)

    example:
        for pid in ProcessTool.find_senna_processes():
            process = SennaProcess(processPid=pid)
            print(process.processName, process.sennaProcessStarterName)
```

**Attributs ajoutés par cette classe**

| Attribut | Modifiable | Description |
| --- | --- | --- |
| `sennaProcessStarterName` | non | name of the program of senna which started the program, "" if it is unknown or if the program is not started by senna (str) |
| `sennaProcessIsChild` | non | allow to know if the program was started by a program of senna, without the ProcessTool: it received the mark of its parent (bool) |

**Méthodes de ses mères réécrites par cette classe** : `get_kept_informations_names`, `search_process_informations`, `restore_process_informations`, `to_dict`

## MainProcess

Fichier : [`classes/utils/processes/mainProcess.py`](../../../classes/utils/processes/mainProcess.py) · Hérite de : `SennaProcess`

```text
class contained all informations of the program which executes senna, searched with the ProcessTool:
```

**Méthodes de ses mères réécrites par cette classe** : `refresh`, `update`
