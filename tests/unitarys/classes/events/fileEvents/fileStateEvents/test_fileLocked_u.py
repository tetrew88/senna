"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileLocked
    target = FileTarget()
    mothers = (FileStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "fileStateEvent",
        "event": "file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file locked event",
        "classDescription": "class contained all basic information/functinality of a file locked event"
    }
