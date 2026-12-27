"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileMoved
    target = BytesLogFileTarget()
    mothers = (BytesFileMoved, LogFileMoved, BytesLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "bytesLogFileManipulationEvent",
        "event": "bytes log file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file moved event",
        "classDescription": "class contained all basic information/functinality of a bytes log file moved event"
    }
