"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedChangeFolderState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeFolderState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeFolderState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeFolderState
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "folderStateError",
        "event": "failed change folder state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change folder state error",
        "classDescription": "class contained all basic information/functinality of a failed change folder state error"
    }
