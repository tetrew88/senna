"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.failedRemoveUserMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveUserMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveUserMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveUserMonitorTag
    target = UserMonitorTarget()
    mothers = (FailedRemoveMonitorTag, UserMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "userMonitorTagsError",
        "event": "failed remove user monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove user monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove user monitor tag error"
    }
