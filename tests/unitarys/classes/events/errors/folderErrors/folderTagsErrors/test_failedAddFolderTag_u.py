"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderTagsErrors.failedAddFolderTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddFolderTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddFolderTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddFolderTag
    target = FolderTarget()
    mothers = (FolderTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "folderTagsError",
        "event": "failed add folder tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add folder tag error",
        "classDescription": "class contained all basic information/functinality of a failed add folder tag error"
    }
