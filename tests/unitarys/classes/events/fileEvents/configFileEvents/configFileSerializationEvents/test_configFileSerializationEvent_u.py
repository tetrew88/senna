"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileSerializationEvents.configFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileSerializationEvent
    target = ConfigFileTarget()
    mothers = (FileSerializationEvent, ConfigFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "configFileSerializationEvent",
        "event": "config file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file serialization event",
        "classDescription": "class contained all basic information/functinality of a config file serialization event"
    }
