"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileSerializationEvents.bytesConfigFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileSerialized
    target = BytesConfigFileTarget()
    mothers = (BytesFileSerialized, ConfigFileSerialized, BytesConfigFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesConfigFileSerializationEvent",
        "event": "bytes config file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file serialized event",
        "classDescription": "class contained all basic information/functinality of a bytes config file serialized event"
    }
