"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorTagsErrors.userMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorTagsError
    target = UserMonitorTarget()
    mothers = (MonitorTagsError, UserMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "userMonitorTagsError",
        "event": "user monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user monitor tags error",
        "classDescription": "class contained all basic information/functinality of a user monitor tags error"
    }
