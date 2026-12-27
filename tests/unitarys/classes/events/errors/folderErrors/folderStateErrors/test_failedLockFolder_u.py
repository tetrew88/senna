"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedLockFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockFolder
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "folderStateError",
        "event": "failed lock folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock folder error",
        "classDescription": "class contained all basic information/functinality of a failed lock folder error"
    }
