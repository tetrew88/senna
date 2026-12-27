"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileWriteEvents.fileWritten import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileWritten_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileWritten

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileWritten
    target = FileTarget()
    mothers = (FileWriteEvent,)
    defaultValues = {
        "fileAction": "write",
        "eventType": "fileWriteEvent",
        "event": "file written",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file written event",
        "classDescription": "class contained all basic information/functinality of a file written event"
    }
