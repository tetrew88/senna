"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.failedUpdateJsonFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonFileTags
    target = JsonFileTarget()
    mothers = (FailedUpdateFileTags, JsonFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "jsonFileTagsError",
        "event": "failed update json file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update json file tags error"
    }
