"""extra import"""
import importlib
import inspect
import os
import threading

"""core imports"""
from globalValues import CLASS_FILE_EXTENSION
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of class registry"
BASIC_CLASS_DESCRIPTION = "class which gives a class of the core or of a mod from its name"

class ClassRegistry(MainClass):
    """
        class which gives a class of the core or of a mod from its name:
        a program receives the text "RamAlmostFull", the registry gives the class RamAlmostFull

            the classes of the core have nothing to write here:
                the registry reads the names of the files of the folder "classes" when it is created
                a new class is known as soon as its file exists, if the file has the same name as the class (ram.py -> Ram)
                the file of a class is loaded only when the class is asked for the first time

            the classes of the mods are added with register_class

            a name which is not in the registry is always refused

            heritage:
                MainClass

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                registry informations (never saved: a registry loaded from a dict only knows the classes of the core):
                    coreClassesPaths: python paths of the classes of the core, found automatically (dict ({name of the class: path})) (readonly)
                    modClasses: classes added by the mods (dict ({name of the class: class})) (readonly)
                    classesNames: names of all the known classes, in alphabetical order (list(str)) (readonly)
                    classesCount: number of known classes (int) (readonly)
                    modClassesCount: number of classes added by the mods (int) (readonly)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    check_class_conformity: method used for check if a value is a class which inherits of MainClass (return: bool)
                    get_registry_name: method used for get the name used by the registry for a class (return: str ("" if the name is not usable))
                    find_core_classes_paths: method used for find the classes in the files of the core (return: dict ({name of the class: path}))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ClassRegistry)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ClassRegistry)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ClassRegistry)

                check methods:
                    check_coreClassesPaths_conformity: method used for check the conformity of the coreClassesPaths attribute (return: bool)
                    check_modClasses_conformity: method used for check the conformity of the modClasses attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                have methods:
                    have_class: method used for check if a name is known by the registry (return: bool)

                add methods:
                    register_class: method used for add the class of a mod (return: bool)

                remove methods:
                    unregister_class: method used for remove the class of a mod (return: bool)

                search methods:
                    get_class: method used for get a class from its name (return: class (None if the name is unknown))
                    get_class_name: method used for get the name to send with an instance (return: str ("" if its class is unknown))
                    search_classes_names: method used for get the names which contain a text (return: list(str))

                creation methods:
                    create_instance_from_dict: method used for build again an instance from its dict, with the good class (return: class instance (None if the data is refused))

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (a locked registry gives its classes, but it refuses to add or remove one: lock it when all the mods are loaded)
    """

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "ClassRegistry", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ClassRegistry", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
                               id=id,
                               readOnly=readOnly,
                               classType=classType,
                               description=description,
                               extraData=extraData,
                               classId=classId,
                               classLevel=classLevel,
                               classCode=classCode,
                               className=className,
                               isActive=isActive,
                               instanceVersion=instanceVersion,
                               classDescription=classDescription,
                               tags=tags,
                               sourceName=sourceName,
                               timeToLive=timeToLive,
                               priority=priority
                               )

            self._coreClassesPaths = self.find_core_classes_paths()
            self._modClasses = {}

            # lock: two threads never modify the registry at the same time
            self._registryLock = threading.RLock()

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_class_conformity(value):
        """
            method used for check if a value is a class (not an instance) which inherits of MainClass

                return:
                    bool
        """
        classIsConform = False

        if inspect.isclass(value) and issubclass(value, MainClass):
            classIsConform = True

        return classIsConform

    @staticmethod
    def get_registry_name(name: str):
        """
            method used for get the name used by the registry for a class: its first letter is always a capital letter
            (the className of MainClass is "mainClass", and the file of Ram is ram.py: the registry finds them too)

                examples:
                    "Ram" -> "Ram"
                    "mainClass" -> "MainClass"

                return:
                    str ("" if the name is not usable)
        """
        registryName = ""

        # isidentifier: a name of class only contains letters, numbers and _, never a path
        if MainClass.check_attribute_type_conformity(name, str) and name.isidentifier():
            registryName = name[0].upper() + name[1:]

        return registryName

    @staticmethod
    def find_core_classes_paths():
        """
            method used for find the classes of the core: it reads the names of the files, without loading them

                example:
                    classes/monitors/monitor.py -> {"Monitor": "classes.monitors.monitor"}

                return:
                    dict ({name of the class: python path of its file})
        """
        classesPaths = {}

        # folder "classes": the one which contains the file of MainClass
        classesFolder = os.path.dirname(os.path.abspath(inspect.getfile(MainClass)))
        coreFolder = os.path.dirname(classesFolder)

        for folderPath, foldersNames, filesNames in os.walk(classesFolder):
            # example: classes/monitors -> classes.monitors
            pythonFolder = os.path.relpath(folderPath, coreFolder).replace(os.sep, ".")

            for fileName in filesNames:
                moduleName, extension = os.path.splitext(fileName)
                className = ClassRegistry.get_registry_name(moduleName)

                # __init__.py contains no class
                if extension == CLASS_FILE_EXTENSION and className != "" and moduleName.startswith("__") == False:
                    classesPaths[className] = f"{pythonFolder}.{moduleName}"

        return classesPaths

    ###Properties###
    @property
    def coreClassesPaths(self):
        # copy: the registry can not be modified from the outside
        return self._coreClassesPaths.copy()

    @coreClassesPaths.setter
    def coreClassesPaths(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def modClasses(self):
        # copy: the registry can not be modified from the outside
        return self._modClasses.copy()

    @modClasses.setter
    def modClasses(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def classesNames(self):
        # set: a class of the core replaced by a mod is counted only one time
        return sorted(set(self.coreClassesPaths) | set(self.modClasses))

    @classesNames.setter
    def classesNames(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def classesCount(self):
        return len(self.classesNames)

    @classesCount.setter
    def classesCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def modClassesCount(self):
        return len(self.modClasses)

    @modClassesCount.setter
    def modClassesCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_coreClassesPaths_conformity(self):
        """
            method used for check the coreClassesPaths attribute conformity

                return:
                    bool
        """
        coreClassesPathsIsConform = False

        if self.check_attribute_type_conformity(self._coreClassesPaths, dict):
            if all(self.check_attribute_type_conformity(path, str) for path in self.coreClassesPaths.values()):
                coreClassesPathsIsConform = True

        return coreClassesPathsIsConform

    def check_modClasses_conformity(self):
        """
            method used for check the modClasses attribute conformity

                return:
                    bool
        """
        modClassesIsConform = False

        if self.check_attribute_type_conformity(self._modClasses, dict):
            if all(self.check_class_conformity(modClass) for modClass in self.modClasses.values()):
                modClassesIsConform = True

        return modClassesIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if self.check_coreClassesPaths_conformity() and self.check_modClasses_conformity():
                attributesAreConform = True

        return attributesAreConform

    """have methods"""
    def have_class(self, name: str):
        """
            method used for check if a name is known by the registry

                return:
                    bool
        """
        registryName = self.get_registry_name(name)

        return registryName in self._modClasses or registryName in self._coreClassesPaths

    """add methods"""
    def register_class(self, modClass: type, replaceClass: bool = False):
        """
            method used for add the class of a mod, its name in the registry is the name of the class
            (replaceClass: True for replace a known class by the one of the mod, which must inherit of the replaced class)

                example:
                    class RainDetected(Event):
                        ...

                    registry.register_class(RainDetected)

                return:
                    bool (False if the registry is locked, if the class is not conform, or if the name is already used)
        """
        success = False

        if self.readOnly == False and self.check_class_conformity(modClass):
            registryName = self.get_registry_name(modClass.__name__)

            with self._registryLock:
                if registryName != "":
                    if self.have_class(registryName) == False:
                        success = True

                    elif replaceClass == True:
                        knownClass = self.get_class(registryName)

                        # the daughter has all the methods of the replaced class: the programs which use it still work
                        if knownClass is not None and modClass is not knownClass and issubclass(modClass, knownClass):
                            success = True

                if success:
                    self._modClasses[registryName] = modClass
                    self.update_update_informations()

        return success

    """remove methods"""
    def unregister_class(self, name: str):
        """
            method used for remove the class of a mod
            (a class of the core can not be removed, and if the mod replaced it, the class of the core comes back)

                return:
                    bool (False if the registry is locked, or if no mod added this name)
        """
        success = False

        if self.readOnly == False:
            registryName = self.get_registry_name(name)

            with self._registryLock:
                if registryName in self._modClasses:
                    del self._modClasses[registryName]
                    self.update_update_informations()
                    success = True

        return success

    """search methods"""
    def get_class(self, name: str):
        """
            method used for get a class from its name
            (the class of a mod is searched first: it can replace a class of the core)

                example:
                    registry.get_class("Ram") -> class Ram

                return:
                    class (None if the name is unknown, or if the file of the class can not be loaded)
        """
        foundClass = None
        registryName = self.get_registry_name(name)

        if registryName in self._modClasses:
            foundClass = self._modClasses[registryName]

        elif registryName in self._coreClassesPaths:
            try:
                # import_module: same work as "from classes... import ...", but with a path known during the execution
                # python loads the file only the first time, it keeps it in memory for the next times
                module = importlib.import_module(self._coreClassesPaths[registryName])
                coreClass = getattr(module, registryName)

                if self.check_class_conformity(coreClass):
                    foundClass = coreClass
            except Exception as error:
                foundClass = None

        return foundClass

    def get_class_name(self, instance: MainClass):
        """
            method used for get the name to send with an instance: the other program gives it to its own registry
            (safer than className: the class of a mod which does not change its className has the one of its mother)

                return:
                    str ("" if the class of the instance is unknown)
        """
        className = ""

        if self.check_attribute_type_conformity(instance, MainClass):
            registryName = self.get_registry_name(type(instance).__name__)
            knownClass = self.get_class(registryName)

            # issubclass: if a mod replaced the class, an instance of the replaced class keeps its name
            if knownClass is not None and issubclass(knownClass, type(instance)):
                className = registryName

        return className

    def search_classes_names(self, text: str):
        """
            method used for get the names which contain a text, capital letters or not

                example:
                    registry.search_classes_names("ramalmost") -> ["RamAlmostFull"]

                return:
                    list(str) (in alphabetical order)
        """
        foundNames = []

        if self.check_attribute_type_conformity(text, str):
            for name in self.classesNames:
                if text.lower() in name.lower():
                    foundNames.append(name)

        return foundNames

    """creation methods"""
    def create_instance_from_dict(self, data: dict, name: str = "", awaitedClass: type = MainClass):
        """
            method used for build again an instance from its dict (given by to_dict), with the good class
            (name: name given by get_class_name, "" for use the className written in the dict)
            (awaitedClass: any other class is refused, example: Event for accept only the events and the errors)

                example:
                    registry.create_instance_from_dict(ram.to_dict()) -> the same ram

                return:
                    class instance (None if the class is unknown, not awaited, or if a data is bad)
        """
        instance = None

        if self.check_attribute_type_conformity(data, dict) and self.check_class_conformity(awaitedClass):
            if name == "":
                name = data.get("className", "")

            foundClass = self.get_class(name)

            if foundClass is not None and issubclass(foundClass, awaitedClass):
                try:
                    instance = foundClass.__init_from_dict__(data)
                except Exception as error:
                    instance = None

        return instance

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                coreClassesPaths: {len(self.coreClassesPaths)} classes\n\
                modClasses: {sorted(self.modClasses)}\n")
        else:
            return NOT_CONFORM_TEXT
