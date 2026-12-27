"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileSerializationEvents.configFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileDeserialized
    target = ConfigFileTarget()
    mothers = (FileDeserialized, ConfigFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "configFileSerializationEvent",
        "event": "config file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file deserialized event",
        "classDescription": "class contained all basic information/functinality of a config file deserialized event"
    }
