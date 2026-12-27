"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileTagsErrors.failedUpdateJsonConfigFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonConfigFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonConfigFileTags
    target = JsonConfigFileTarget()
    mothers = (FailedUpdateJsonFileTags, FailedUpdateConfigFileTags, JsonConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "jsonConfigFileTagsError",
        "event": "failed update json config file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json config file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update json config file tags error"
    }
