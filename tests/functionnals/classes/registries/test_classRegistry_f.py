"""extra import"""
import json
import unittest

"""core imports"""
from classes.events.event import Event
from classes.events.classRegistryEvents.classRegistryOperationEvents.modClassRegistered import ModClassRegistered
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.registryClassNotFound import RegistryClassNotFound
from classes.registries.classRegistry import *

class Test_classRegistry_f(unittest.TestCase):
    """
        functional testing class of the ClassRegistry

            test scenarios:
                1. All the classes of the core are found: this test fails if the file of a new class has not the same name as its class
                2. All the events and errors of the core are sent in json, then built again with the same class
                3. A mod adds its class, then an event of the mod is received by another program
                4. A program creates the events of its registry, then sends them
    """

    def test_scenario_all_the_classes_of_the_core(self):
        registry = ClassRegistry()
        classesFolder = os.path.dirname(os.path.abspath(inspect.getfile(MainClass)))
        filesCount = 0

        for folderPath, foldersNames, filesNames in os.walk(classesFolder):
            filesCount += len([name for name in filesNames if name.endswith(CLASS_FILE_EXTENSION) and name != "__init__.py"])

        # two files with the same name give only one class: the count is then different
        assert len(registry.coreClassesPaths) == filesCount

        for name in registry.coreClassesPaths:
            foundClass = registry.get_class(name)
            assert foundClass is not None, name
            assert foundClass.__name__ == name

    def test_scenario_all_the_events_of_the_core(self):
        registry = ClassRegistry()
        eventsCount = 0

        for name in registry.classesNames:
            eventClass = registry.get_class(name)

            if issubclass(eventClass, Event):
                event = eventClass()
                receivedData = json.loads(event.to_json())
                received = registry.create_instance_from_dict(receivedData, awaitedClass=Event)

                assert type(received) is eventClass, name
                assert received.uuid == event.uuid, name
                assert received.checksum == event.checksum, name
                eventsCount += 1

        assert eventsCount > 1000

    def test_scenario_event_of_a_mod(self):
        class RainDetected(Event):
            """
                example of mod: it keeps the className of its mother
            """
            pass

        # the two programs install the same mod, then lock their registry
        senderRegistry = ClassRegistry(readOnly=False)
        receiverRegistry = ClassRegistry(readOnly=False)

        for registry in (senderRegistry, receiverRegistry):
            assert registry.register_class(RainDetected) == True
            assert registry.lock() == True

        event = RainDetected(event="rain detected", description="garden")
        sentText = json.dumps({"name": senderRegistry.get_class_name(event), "data": event.to_dict()})

        receivedContent = json.loads(sentText)
        received = receiverRegistry.create_instance_from_dict(receivedContent["data"], receivedContent["name"], Event)
        assert type(received) is RainDetected
        assert received == event
        assert received.description == "garden"

        # a program without the mod refuses the event
        assert ClassRegistry().create_instance_from_dict(receivedContent["data"], receivedContent["name"], Event) is None

    def test_scenario_events_created_by_a_program(self):
        # the registry never creates its events by itself: the program which uses it chooses to do it
        registry = ClassRegistry(readOnly=False)
        modClass = type("RainDetected", (Event,), {})

        assert registry.register_class(modClass) == True
        event = ModClassRegistered(registryClassName="RainDetected", readOnly=False)
        assert event.set_target_from_registry(registry) == True
        assert event.targetRegistryModClassesCount == 1
        assert event.targetRegistryIsLocked == False

        registry.lock()
        assert registry.get_class("SnowDetected") is None
        error = RegistryClassNotFound(registryClassName="SnowDetected", readOnly=False)
        assert error.set_target_from_registry(registry) == True
        assert error.eventCode == 404
        assert error.targetRegistryIsLocked == True

        # the events of the registry can be sent to another program too
        for sent in (event, error):
            received = ClassRegistry().create_instance_from_dict(json.loads(sent.to_json()), awaitedClass=Event)
            assert type(received) is type(sent)
            assert received == sent
