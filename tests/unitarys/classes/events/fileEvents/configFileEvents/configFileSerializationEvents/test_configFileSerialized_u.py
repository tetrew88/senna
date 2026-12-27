"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileSerializationEvents.configFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileSerialized
    target = ConfigFileTarget()
    mothers = (FileSerialized, ConfigFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "configFileSerializationEvent",
        "event": "config file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file serialized event",
        "classDescription": "class contained all basic information/functinality of a config file serialized event"
    }
