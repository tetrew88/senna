"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileSerializationEvents.bytesConfigFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileDeserialized
    target = BytesConfigFileTarget()
    mothers = (BytesFileDeserialized, ConfigFileDeserialized, BytesConfigFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesConfigFileSerializationEvent",
        "event": "bytes config file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file deserialized event",
        "classDescription": "class contained all basic information/functinality of a bytes config file deserialized event"
    }
