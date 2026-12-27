"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileTagsErrors.failedUpdateConfigFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateConfigFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateConfigFileTags
    target = ConfigFileTarget()
    mothers = (FailedUpdateFileTags, ConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "configFileTagsError",
        "event": "failed update config file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update config file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update config file tags error"
    }
