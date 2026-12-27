"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedUpdateOperatingSystemTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateOperatingSystemTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateOperatingSystemTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateOperatingSystemTags
    target = OperatingSystemTarget()
    mothers = (FailedUpdateSystemComponentTags, OperatingSystemTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "operatingSystemTagsError",
        "event": "failed update operating system tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update operating system tags error",
        "classDescription": "class contained all basic information/functinality of a failed update operating system tags error"
    }
