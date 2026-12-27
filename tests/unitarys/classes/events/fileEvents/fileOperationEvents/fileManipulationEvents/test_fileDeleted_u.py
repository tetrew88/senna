"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileDeleted
    target = FileTarget()
    mothers = (FileManipulationEvent,)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "fileManipulationEvent",
        "event": "file deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file deleted event",
        "classDescription": "class contained all basic information/functinality of a file deleted event"
    }
