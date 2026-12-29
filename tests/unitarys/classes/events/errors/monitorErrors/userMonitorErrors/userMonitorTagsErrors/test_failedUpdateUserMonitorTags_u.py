"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.failedUpdateUserMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserMonitorTags
    target = UserMonitorTarget()
    mothers = (FailedUpdateMonitorTags, UserMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "userMonitorTagsError",
        "event": "failed update user monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update user monitor tags error"
    }
