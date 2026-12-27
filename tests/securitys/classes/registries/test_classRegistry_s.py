"""extra import"""
import threading
import unittest
from unittest import mock

"""core imports"""
from classes.events.event import Event
from classes.monitors.monitor import Monitor
from classes.registries.classRegistry import *

class Test_classRegistry_s(unittest.TestCase):
    """
        security testing class of the ClassRegistry

            test scenarios:
                1. A name received from the outside never loads something else than a class of the registry
                2. A locked registry can not be modified
                3. A mod can not replace a class by accident, or by a class which is not compatible
                4. Several threads add the same name at the same time: only one succeeds
                5. A class which is not awaited is never created
                6. The mods are never written in the saved data
    """

    def test_security_names_from_the_outside(self):
        registry = ClassRegistry()

        with mock.patch("classes.registries.classRegistry.importlib.import_module") as importModule:
            for name in ("os", "os.system", "sys", "subprocess", "builtins.eval", "classes.mainClass", "../../secret", "..\\secret", "Ram\n", "Ram\x00", "__init__", "", " ", 1, None, [], {}, b"Ram"):
                assert registry.have_class(name) == False, name
                assert registry.get_class(name) is None, name
                assert registry.create_instance_from_dict({"className": name}) is None, name

            importModule.assert_not_called()

    def test_security_locked_registry(self):
        class RainDetected(Event):
            pass

        registry = ClassRegistry(readOnly=False)
        assert registry.register_class(RainDetected) == True
        registry.lock()

        assert registry.register_class(type("SnowDetected", (Event,), {})) == False
        assert registry.unregister_class("RainDetected") == False

        # the dicts given are copies
        registry.modClasses.clear()
        registry.coreClassesPaths["Os"] = "os"
        assert registry.get_class("RainDetected") is RainDetected
        assert registry.get_class("Os") is None

    def test_security_replaced_class(self):
        registry = ClassRegistry(readOnly=False)

        assert registry.register_class(type("Monitor", (Monitor,), {})) == False
        assert registry.register_class(type("Monitor", (Event,), {}), replaceClass=True) == False
        assert registry.get_class("Monitor") is Monitor

    def test_security_several_threads(self):
        registry = ClassRegistry(readOnly=False)
        results = []

        def register():
            results.append(registry.register_class(type("RainDetected", (Event,), {})))

        threads = [threading.Thread(target=register) for number in range(20)]

        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        assert results.count(True) == 1
        assert len(results) == 20

    def test_security_class_not_awaited(self):
        registry = ClassRegistry()

        with mock.patch.object(Monitor, "__init__") as init:
            assert registry.create_instance_from_dict({"className": "Monitor"}, awaitedClass=Event) is None
            init.assert_not_called()

    def test_security_saved_data(self):
        registry = ClassRegistry(readOnly=False)
        registry.register_class(type("RainDetected", (Event,), {}))

        assert "RainDetected" not in registry.to_json()

        # a loaded registry only knows the classes of the core: the mods are registered again at each start
        loaded = ClassRegistry.__init_from_json__(registry.to_json())
        assert loaded.modClasses == {}
        assert loaded.have_class("Monitor") == True
