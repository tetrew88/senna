"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileSerializationEvents.bytesFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileDeserialized
    target = BytesFileTarget()
    mothers = (FileDeserialized, BytesFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesFileSerializationEvent",
        "event": "bytes file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file deserialized event",
        "classDescription": "class contained all basic information/functinality of a bytes file deserialized event"
    }
