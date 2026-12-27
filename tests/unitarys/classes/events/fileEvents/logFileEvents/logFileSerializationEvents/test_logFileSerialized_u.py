"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileSerializationEvents.logFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileSerialized
    target = LogFileTarget()
    mothers = (FileSerialized, LogFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "logFileSerializationEvent",
        "event": "log file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file serialized event",
        "classDescription": "class contained all basic information/functinality of a log file serialized event"
    }
