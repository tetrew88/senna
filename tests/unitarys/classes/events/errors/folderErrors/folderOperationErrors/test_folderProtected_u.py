"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderOperationErrors.folderProtected import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderProtected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderProtected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderProtected
    target = FolderTarget()
    mothers = (FolderOperationError,)
    defaultValues = {
        "folderAction": "",
        "eventType": "folderOperationError",
        "event": "folder protected",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of folder protected error",
        "classDescription": "class contained all basic information/functinality of a folder protected error"
    }
