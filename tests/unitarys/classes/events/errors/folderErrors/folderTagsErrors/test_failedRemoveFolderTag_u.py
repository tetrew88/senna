"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderTagsErrors.failedRemoveFolderTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveFolderTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveFolderTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveFolderTag
    target = FolderTarget()
    mothers = (FolderTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "folderTagsError",
        "event": "failed remove folder tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove folder tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove folder tag error"
    }
