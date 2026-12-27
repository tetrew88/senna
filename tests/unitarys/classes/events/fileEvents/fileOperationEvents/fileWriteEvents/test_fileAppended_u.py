"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileWriteEvents.fileAppended import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileAppended_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileAppended

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileAppended
    target = FileTarget()
    mothers = (FileWriteEvent,)
    defaultValues = {
        "fileAction": "append",
        "eventType": "fileWriteEvent",
        "event": "file appended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file appended event",
        "classDescription": "class contained all basic information/functinality of a file appended event"
    }
