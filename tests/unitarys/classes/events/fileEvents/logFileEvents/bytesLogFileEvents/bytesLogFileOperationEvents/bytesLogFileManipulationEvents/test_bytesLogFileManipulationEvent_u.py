"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileManipulationEvent
    target = BytesLogFileTarget()
    mothers = (BytesFileManipulationEvent, LogFileManipulationEvent, BytesLogFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "bytesLogFileManipulationEvent",
        "event": "bytes log file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file manipulation event",
        "classDescription": "class contained all basic information/functinality of a bytes log file manipulation event"
    }
