"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderOperationError
    target = FolderTarget()
    mothers = (FolderOperationEvent, FolderError)
    defaultValues = {
        "folderAction": "",
        "eventType": "folderOperationError",
        "event": "folder operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of folder operation error",
        "classDescription": "class contained all basic information/functinality of all folder operation error of the core"
    }
