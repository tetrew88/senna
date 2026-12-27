"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderTagsErrors.failedUpdateFolderTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFolderTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFolderTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFolderTags
    target = FolderTarget()
    mothers = (FolderTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "folderTagsError",
        "event": "failed update folder tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update folder tags error",
        "classDescription": "class contained all basic information/functinality of a failed update folder tags error"
    }
