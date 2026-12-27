"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileMoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileMoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileMoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileMoved
    target = FileTarget()
    mothers = (FileManipulationEvent,)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "fileManipulationEvent",
        "event": "file moved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file moved event",
        "classDescription": "class contained all basic information/functinality of a file moved event"
    }
