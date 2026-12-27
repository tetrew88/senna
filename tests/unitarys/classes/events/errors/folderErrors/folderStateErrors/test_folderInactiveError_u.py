"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderInactiveError
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "folderStateError",
        "event": "folder inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of folder inactive error",
        "classDescription": "class contained all basic information/functinality of a folder inactive error"
    }
