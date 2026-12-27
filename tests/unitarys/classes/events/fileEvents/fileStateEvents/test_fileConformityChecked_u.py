"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileStateEvents.fileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_fileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FileConformityChecked
    target = FileTarget()
    mothers = (FileStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "fileStateEvent",
        "event": "file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of file conformity checked event",
        "classDescription": "class contained all basic information/functinality of a file conformity checked event"
    }
