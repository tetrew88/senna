"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.failedUpdateFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateFileTags
    target = FileTarget()
    mothers = (FileTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "fileTagsError",
        "event": "failed update file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update file tags error"
    }
