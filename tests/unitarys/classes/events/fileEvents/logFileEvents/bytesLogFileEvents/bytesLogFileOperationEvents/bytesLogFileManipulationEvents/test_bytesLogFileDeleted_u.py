"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileDeleted
    target = BytesLogFileTarget()
    mothers = (BytesFileDeleted, LogFileDeleted, BytesLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "bytesLogFileManipulationEvent",
        "event": "bytes log file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file deleted event",
        "classDescription": "class contained all basic information/functinality of a bytes log file deleted event"
    }
