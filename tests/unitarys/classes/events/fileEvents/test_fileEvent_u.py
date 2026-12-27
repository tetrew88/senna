"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileEvent
    target = FileTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "fileEvent",
        "event": "file event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file event",
        "classDescription": "class contained all basic information/functinality of all file event of the core"
    }
