"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileRenamed
    target = BytesLogFileTarget()
    mothers = (BytesFileRenamed, LogFileRenamed, BytesLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "bytesLogFileManipulationEvent",
        "event": "bytes log file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file renamed event",
        "classDescription": "class contained all basic information/functinality of a bytes log file renamed event"
    }
