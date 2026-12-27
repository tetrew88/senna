"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileOperationEvent
    target = FileTarget()
    mothers = (FileEvent,)
    defaultValues = {
        "fileAction": "",
        "eventType": "fileOperationEvent",
        "event": "file operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file operation event",
        "classDescription": "class contained all basic information/functinality of all file operation event of the core"
    }
