"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileUnlocked
    target = FileTarget()
    mothers = (FileStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "fileStateEvent",
        "event": "file unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file unlocked event",
        "classDescription": "class contained all basic information/functinality of a file unlocked event"
    }
