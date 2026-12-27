"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderNotFound
    target = FolderTarget()
    mothers = (FolderOperationError,)
    defaultValues = {
        "folderAction": "",
        "eventType": "folderOperationError",
        "event": "folder not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of folder not found error",
        "classDescription": "class contained all basic information/functinality of a folder not found error"
    }
