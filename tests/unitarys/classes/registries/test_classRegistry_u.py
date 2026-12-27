"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.events.event import Event
from classes.monitors.monitor import Monitor
from classes.registries.classRegistry import *
from classes.systems.systemComponents.systemStockages.ram import Ram
from tests.commons.commonClassTests_u import *

class Test_classRegistry_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ClassRegistry

            heritage:
                CommonClassTests_u

            attributes:
                registry: class to test

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                check_class_conformity
                get_registry_name
                find_core_classes_paths
                properties
                check methods
                have_class
                register_class
                register_class refusals
                register_class with replaceClass
                unregister_class
                get_class
                get_class of a bad file
                get_class_name
                search_classes_names
                create_instance_from_dict
                create_instance_from_dict refusals
                __str__
    """

    coreClass = ClassRegistry

    def setUp(self):
        self.registry = ClassRegistry(id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)
        self.instance = self.registry

    def test_class_conformity(self):
        assert isinstance(self.registry, MainClass)
        assert self.registry.classType == "ClassRegistry"
        assert self.registry.className == "ClassRegistry"
        assert self.registry.isConform == True

    def test_creation(self):
        assert self.registry.id == 1
        assert self.registry.description == "testDescription"
        assert self.registry.modClasses == {}
        assert ClassRegistry().readOnly == True

    def test_creation_with_bad_values(self):
        for values in ({"id": "bad"}, {"readOnly": 1}, {"tags": [1]}):
            with self.assertRaises(TypeError):
                ClassRegistry(**values)

    def test_check_class_conformity(self):
        for value in (MainClass, Ram, Event):
            assert ClassRegistry.check_class_conformity(value) == True, value
        for value in (Event(), str, "Ram", None):
            assert ClassRegistry.check_class_conformity(value) == False, value

    def test_get_registry_name(self):
        for name, awaitedName in [("Ram", "Ram"), ("ram", "Ram"), ("mainClass", "MainClass")]:
            assert ClassRegistry.get_registry_name(name) == awaitedName
        for name in ("", "classes.mainClass", "../ram", "my class", 1, None, ["Ram"]):
            assert ClassRegistry.get_registry_name(name) == "", name

    def test_find_core_classes_paths(self):
        paths = ClassRegistry.find_core_classes_paths()

        assert paths["MainClass"] == "classes.mainClass"
        assert paths["Monitor"] == "classes.monitors.monitor"
        assert paths["ClassRegistry"] == "classes.registries.classRegistry"

        # only the python files which contain a class are kept
        files = [(os.path.dirname(os.path.abspath(inspect.getfile(MainClass))), [], ["ram.py", "__init__.py", "ram.pyc", "notes.txt", "my file.py"])]
        with mock.patch("classes.registries.classRegistry.os.walk", return_value=files):
            assert list(ClassRegistry.find_core_classes_paths()) == ["Ram"]

    def test_properties(self):
        # the dicts given are copies
        self.registry.coreClassesPaths.clear()
        self.registry.modClasses["Bad"] = Ram
        assert self.registry.have_class("Ram") == True
        assert self.registry.modClasses == {}

        assert self.registry.classesNames == sorted(self.registry.coreClassesPaths)

        for name in ("coreClassesPaths", "modClasses", "classesNames", "classesCount", "modClassesCount"):
            with self.assertRaises(PermissionError):
                setattr(self.registry, name, {})

    def test_check_methods(self):
        for name, badValue in [("coreClassesPaths", None), ("coreClassesPaths", {"Ram": 1}), ("modClasses", []), ("modClasses", {"Ram": "Ram"})]:
            registry = ClassRegistry()
            assert getattr(registry, f"check_{name}_conformity")() == True
            setattr(registry, f"_{name}", badValue)
            assert getattr(registry, f"check_{name}_conformity")() == False
            assert registry.check_attributes_conformity() == False

        registry = ClassRegistry()
        registry._id = "bad"
        assert registry.check_attributes_conformity() == False

    def test_have_class(self):
        for name in ("Ram", "mainClass", "RamAlmostFull"):
            assert self.registry.have_class(name) == True, name
        for name in ("Unknown", "", None, 1):
            assert self.registry.have_class(name) == False, name

    def test_register_class(self):
        class RainDetected(Event):
            pass

        assert self.registry.register_class(RainDetected) == True
        assert self.registry.modClasses == {"RainDetected": RainDetected}
        assert self.registry.get_class("RainDetected") is RainDetected
        assert "RainDetected" in self.registry.classesNames
        assert self.registry.modClassesCount == 1
        assert self.registry.classesCount == len(self.registry.coreClassesPaths) + 1
        assert self.registry.instanceVersion == 2
        assert self.registry.isConform == True

    def test_register_class_refusals(self):
        class RainDetected(Event):
            pass

        # name already used, by the core or by a mod
        assert self.registry.register_class(Ram) == False
        assert self.registry.register_class(RainDetected) == True
        assert self.registry.register_class(RainDetected) == False

        for value in ("RainDetected", None, str, RainDetected()):
            assert self.registry.register_class(value) == False

        # a class can be created by a program with a name which is not usable
        assert self.registry.register_class(type("bad name", (Event,), {})) == False

        self.registry.lock()
        assert self.registry.register_class(type("SnowDetected", (Event,), {})) == False
        assert list(self.registry.modClasses) == ["RainDetected"]

    def test_register_class_with_replaceClass(self):
        modMonitor = type("Monitor", (Monitor,), {})
        otherMonitor = type("Monitor", (MainClass,), {})

        assert self.registry.register_class(modMonitor) == False
        assert self.registry.register_class(otherMonitor, replaceClass=True) == False
        assert self.registry.register_class(Monitor, replaceClass=True) == False
        assert self.registry.register_class(modMonitor, replaceClass=True) == True
        assert self.registry.get_class("Monitor") is modMonitor

        # the replaced name is not counted two times
        assert self.registry.classesNames == sorted(self.registry.coreClassesPaths)

    def test_unregister_class(self):
        modMonitor = type("Monitor", (Monitor,), {})
        self.registry.register_class(modMonitor, replaceClass=True)

        self.registry.lock()
        assert self.registry.unregister_class("Monitor") == False
        self.registry.unlock()

        # the class of the core comes back, and it can not be removed
        assert self.registry.unregister_class("Monitor") == True
        assert self.registry.get_class("Monitor") is Monitor
        assert self.registry.unregister_class("Monitor") == False
        assert self.registry.unregister_class(None) == False
        assert self.registry.get_class("Monitor") is Monitor

    def test_get_class(self):
        assert self.registry.get_class("Ram") is Ram
        assert self.registry.get_class("mainClass") is MainClass
        for name in ("Unknown", "", None):
            assert self.registry.get_class(name) is None

    def test_get_class_of_a_bad_file(self):
        # file which does not exist, file without the awaited class, file which contains something else
        for path, name in [("classes.unknownFile", "Unknown"), ("classes.mainClass", "Unknown"), ("classes.mainClass", "Datetime")]:
            self.registry._coreClassesPaths = {name: path}
            assert self.registry.get_class(name) is None

        with mock.patch("classes.registries.classRegistry.importlib.import_module", return_value=mock.Mock(Text=str)):
            self.registry._coreClassesPaths = {"Text": "classes.text"}
            assert self.registry.get_class("Text") is None

    def test_get_class_name(self):
        class RainDetected(Event):
            pass

        assert self.registry.get_class_name(Event()) == "Event"
        assert self.registry.get_class_name(MainClass()) == "MainClass"
        assert self.registry.get_class_name(RainDetected()) == ""
        assert self.registry.get_class_name("Event") == ""

        self.registry.register_class(RainDetected)
        assert self.registry.get_class_name(RainDetected()) == "RainDetected"

        # same name as a class of the core, but it is not this class
        assert self.registry.get_class_name(type("Ram", (Event,), {})()) == ""

        # an instance of the replaced class and an instance of the mod have the same name
        modMonitor = type("Monitor", (Monitor,), {})
        self.registry.register_class(modMonitor, replaceClass=True)
        assert self.registry.get_class_name(Monitor()) == "Monitor"
        assert self.registry.get_class_name(modMonitor()) == "Monitor"

    def test_search_classes_names(self):
        assert self.registry.search_classes_names("ramalmost") == ["RamAlmostFull"]
        assert self.registry.search_classes_names("") == self.registry.classesNames
        assert self.registry.search_classes_names("doesNotExist") == []
        assert self.registry.search_classes_names(None) == []

    def test_create_instance_from_dict(self):
        monitor = Monitor(monitorName="kitchen")
        rebuilt = self.registry.create_instance_from_dict(monitor.to_dict())
        assert type(rebuilt) is Monitor
        assert rebuilt == monitor
        assert rebuilt.uuid == monitor.uuid

        # the given name is used before the className of the dict
        class RainDetected(Event):
            pass

        self.registry.register_class(RainDetected)
        event = RainDetected()
        rebuilt = self.registry.create_instance_from_dict(event.to_dict(), self.registry.get_class_name(event), Event)
        assert type(rebuilt) is RainDetected
        assert rebuilt == event

    def test_create_instance_from_dict_refusals(self):
        data = Monitor().to_dict()

        assert self.registry.create_instance_from_dict(None) is None
        assert self.registry.create_instance_from_dict({}) is None
        assert self.registry.create_instance_from_dict(data, "Unknown") is None
        assert self.registry.create_instance_from_dict(data, None) is None
        assert self.registry.create_instance_from_dict(data, awaitedClass=Event) is None
        assert self.registry.create_instance_from_dict(data, awaitedClass="Monitor") is None
        assert self.registry.create_instance_from_dict(data | {"monitorInterval": "bad"}) is None

    def test__str__(self):
        self.registry.register_class(type("RainDetected", (Event,), {}))
        text = str(self.registry)
        assert f"coreClassesPaths: {len(self.registry.coreClassesPaths)} classes" in text
        assert "modClasses: ['RainDetected']" in text

        self.registry._modClasses = None
        assert str(self.registry) == NOT_CONFORM_TEXT
