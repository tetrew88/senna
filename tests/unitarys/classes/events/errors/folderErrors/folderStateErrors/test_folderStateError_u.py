"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStateErrors.folderStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderStateError
    target = FolderTarget()
    mothers = (ClassStateError, FolderError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "folderStateError",
        "event": "folder state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder state error",
        "classDescription": "class contained all basic information/functinality of all folder state error of the core"
    }
