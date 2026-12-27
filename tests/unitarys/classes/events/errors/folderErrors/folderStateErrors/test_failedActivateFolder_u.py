"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedActivateFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateFolder
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "folderStateError",
        "event": "failed activate folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate folder error",
        "classDescription": "class contained all basic information/functinality of a failed activate folder error"
    }
