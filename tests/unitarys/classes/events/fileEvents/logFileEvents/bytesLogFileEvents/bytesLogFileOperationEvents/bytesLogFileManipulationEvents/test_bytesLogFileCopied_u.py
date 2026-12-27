"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileCopied
    target = BytesLogFileTarget()
    mothers = (BytesFileCopied, LogFileCopied, BytesLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "bytesLogFileManipulationEvent",
        "event": "bytes log file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file copied event",
        "classDescription": "class contained all basic information/functinality of a bytes log file copied event"
    }
