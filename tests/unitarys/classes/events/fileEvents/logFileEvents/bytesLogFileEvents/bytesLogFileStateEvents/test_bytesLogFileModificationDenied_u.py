"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileModificationDenied
    target = BytesLogFileTarget()
    mothers = (BytesFileModificationDenied, LogFileModificationDenied, BytesLogFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "bytesLogFileStateEvent",
        "event": "bytes log file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of bytes log file modification denied event",
        "classDescription": "class contained all basic information/functinality of a bytes log file modification denied event"
    }
