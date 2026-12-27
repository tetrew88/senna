"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderUnlockedError
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "folderStateError",
        "event": "folder unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of folder unlocked error",
        "classDescription": "class contained all basic information/functinality of a folder unlocked error"
    }
