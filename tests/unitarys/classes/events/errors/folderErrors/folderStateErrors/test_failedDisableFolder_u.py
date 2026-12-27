"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.failedDisableFolder import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableFolder_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableFolder

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableFolder
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "folderStateError",
        "event": "failed disable folder",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable folder error",
        "classDescription": "class contained all basic information/functinality of a failed disable folder error"
    }
