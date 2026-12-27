"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileSerializationEvents.bytesConfigFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileSerializationEvent
    target = BytesConfigFileTarget()
    mothers = (BytesFileSerializationEvent, ConfigFileSerializationEvent, BytesConfigFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesConfigFileSerializationEvent",
        "event": "bytes config file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file serialization event",
        "classDescription": "class contained all basic information/functinality of a bytes config file serialization event"
    }
