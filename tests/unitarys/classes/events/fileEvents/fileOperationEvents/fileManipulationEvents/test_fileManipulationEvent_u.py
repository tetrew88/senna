"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileManipulationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileManipulationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileManipulationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileManipulationEvent
    target = FileTarget()
    mothers = (FileOperationEvent,)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "fileManipulationEvent",
        "event": "file manipulation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file manipulation event",
        "classDescription": "class contained all basic information/functinality of a file manipulation event"
    }
