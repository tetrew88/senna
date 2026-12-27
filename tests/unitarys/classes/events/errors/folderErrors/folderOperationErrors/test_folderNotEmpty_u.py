"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderNotEmpty import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderNotEmpty_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderNotEmpty

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderNotEmpty
    target = FolderTarget()
    mothers = (FolderOperationError,)
    defaultValues = {
        "folderAction": "",
        "eventType": "folderOperationError",
        "event": "folder not empty",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of folder not empty error",
        "classDescription": "class contained all basic information/functinality of a folder not empty error"
    }
