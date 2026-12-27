"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileStateEvent
    target = FileTarget()
    mothers = (ClassStateEvent, FileEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "fileStateEvent",
        "event": "file state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file state event",
        "classDescription": "class contained all basic information/functinality of a file state event"
    }
