"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileDeserialized
    target = BytesLogFileTarget()
    mothers = (BytesFileDeserialized, LogFileDeserialized, BytesLogFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesLogFileSerializationEvent",
        "event": "bytes log file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file deserialized event",
        "classDescription": "class contained all basic information/functinality of a bytes log file deserialized event"
    }
