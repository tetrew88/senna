"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderActiveError
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "folderStateError",
        "event": "folder active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of folder active error",
        "classDescription": "class contained all basic information/functinality of a folder active error"
    }
