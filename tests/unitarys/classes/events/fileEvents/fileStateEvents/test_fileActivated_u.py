"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileActivated
    target = FileTarget()
    mothers = (FileStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "fileStateEvent",
        "event": "file activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file activated event",
        "classDescription": "class contained all basic information/functinality of a file activated event"
    }
