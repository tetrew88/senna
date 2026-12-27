"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderTagsErrors.folderTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_folderTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FolderTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FolderTagsError
    target = FolderTarget()
    mothers = (ClassTagsError, FolderError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "folderTagsError",
        "event": "folder tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of folder tags error",
        "classDescription": "class contained all basic information/functinality of all folder tags error of the core"
    }
