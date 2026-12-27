"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileSerializationEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileSerializationEvent, LogFileSerializationEvent, BytesLogFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesLogFileSerializationEvent",
        "event": "bytes log file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file serialization event",
        "classDescription": "class contained all basic information/functinality of a bytes log file serialization event"
    }
