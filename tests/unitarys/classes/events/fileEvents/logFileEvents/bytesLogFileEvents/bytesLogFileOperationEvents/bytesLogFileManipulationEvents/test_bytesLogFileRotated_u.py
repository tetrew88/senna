"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileOperationEvents.bytesLogFileManipulationEvents.bytesLogFileRotated import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileRotated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileRotated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileRotated
    target = BytesLogFileTarget()
    mothers = (LogFileRotated, BytesLogFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rotate",
        "eventType": "bytesLogFileManipulationEvent",
        "event": "bytes log file rotated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file rotated event",
        "classDescription": "class contained all basic information/functinality of a bytes log file rotated event"
    }
