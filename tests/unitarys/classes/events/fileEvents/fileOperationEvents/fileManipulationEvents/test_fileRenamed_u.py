"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileRenamed
    target = FileTarget()
    mothers = (FileManipulationEvent,)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "fileManipulationEvent",
        "event": "file renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file renamed event",
        "classDescription": "class contained all basic information/functinality of a file renamed event"
    }
