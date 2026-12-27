"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileManipulationEvent
    target = BytesFileTarget()
    mothers = (FileManipulationEvent, BytesFileOperationEvent)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "bytesFileManipulationEvent",
        "event": "bytes file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file manipulation event",
        "classDescription": "class contained all basic information/functinality of a bytes file manipulation event"
    }
