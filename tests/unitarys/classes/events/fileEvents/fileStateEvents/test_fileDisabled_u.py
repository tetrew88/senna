"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileDisabled
    target = FileTarget()
    mothers = (FileStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "fileStateEvent",
        "event": "file disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file disabled event",
        "classDescription": "class contained all basic information/functinality of a file disabled event"
    }
