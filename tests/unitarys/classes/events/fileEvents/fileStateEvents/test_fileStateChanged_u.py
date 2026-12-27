"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileStateChanged
    target = FileTarget()
    mothers = (FileStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "fileStateEvent",
        "event": "file state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file state changed event",
        "classDescription": "class contained all basic information/functinality of a file state changed event"
    }
