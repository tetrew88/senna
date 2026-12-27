"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileSerializationEvents.bytesFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileSerializationEvent
    target = BytesFileTarget()
    mothers = (FileSerializationEvent, BytesFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesFileSerializationEvent",
        "event": "bytes file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file serialization event",
        "classDescription": "class contained all basic information/functinality of a bytes file serialization event"
    }
