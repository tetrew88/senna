"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderPriorityError
    target = FolderTarget()
    mothers = (FolderStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "folderStateError",
        "event": "folder priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of folder priority error",
        "classDescription": "class contained all basic information/functinality of a folder priority error"
    }
