"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileWriteEvents.fileWriteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileWriteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileWriteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileWriteEvent
    target = FileTarget()
    mothers = (FileOperationEvent,)
    defaultValues = {
        "fileAction": "",
        "eventType": "fileWriteEvent",
        "event": "file write event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file write event",
        "classDescription": "class contained all basic information/functinality of a file write event"
    }
