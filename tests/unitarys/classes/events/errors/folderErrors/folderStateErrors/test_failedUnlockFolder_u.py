"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedUnlockFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockFolder
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "folderStateError",
        "event": "failed unlock folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock folder error",
        "classDescription": "class contained all basic information/functinality of a failed unlock folder error"
    }
