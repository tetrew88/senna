"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.filePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_filePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FilePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FilePriorityChanged
    target = FileTarget()
    mothers = (FileStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "fileStateEvent",
        "event": "file priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file priority changed event",
        "classDescription": "class contained all basic information/functinality of a file priority changed event"
    }
