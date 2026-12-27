"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileMoved
    target = BytesFileTarget()
    mothers = (FileMoved, BytesFileManipulationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "bytesFileManipulationEvent",
        "event": "bytes file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file moved event",
        "classDescription": "class contained all basic information/functinality of a bytes file moved event"
    }
