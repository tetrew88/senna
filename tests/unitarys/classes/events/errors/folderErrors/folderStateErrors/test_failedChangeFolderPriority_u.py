"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedChangeFolderPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeFolderPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeFolderPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeFolderPriority
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "folderStateError",
        "event": "failed change folder priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change folder priority error",
        "classDescription": "class contained all basic information/functinality of a failed change folder priority error"
    }
