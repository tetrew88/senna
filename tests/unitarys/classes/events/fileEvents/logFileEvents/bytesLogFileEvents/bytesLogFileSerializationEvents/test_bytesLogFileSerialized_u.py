"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileSerializationEvents.bytesLogFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileSerialized
    target = BytesLogFileTarget()
    mothers = (BytesFileSerialized, LogFileSerialized, BytesLogFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesLogFileSerializationEvent",
        "event": "bytes log file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file serialized event",
        "classDescription": "class contained all basic information/functinality of a bytes log file serialized event"
    }
