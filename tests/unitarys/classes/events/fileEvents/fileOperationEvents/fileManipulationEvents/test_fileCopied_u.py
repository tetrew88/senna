"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileCopied import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileCopied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileCopied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileCopied
    target = FileTarget()
    mothers = (FileManipulationEvent,)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "fileManipulationEvent",
        "event": "file copied",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file copied event",
        "classDescription": "class contained all basic information/functinality of a file copied event"
    }
