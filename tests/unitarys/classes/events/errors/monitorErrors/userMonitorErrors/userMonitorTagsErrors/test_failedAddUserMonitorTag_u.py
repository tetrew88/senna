"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.failedAddUserMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddUserMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddUserMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddUserMonitorTag
    target = UserMonitorTarget()
    mothers = (FailedAddMonitorTag, UserMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "userMonitorTagsError",
        "event": "failed add user monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add user monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add user monitor tag error"
    }
