"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedUpdateUserMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserMonitorTimeToLive
    target = UserMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, UserMonitorLifeCycleError)
    defaultValues = {
        "eventType": "userMonitorLifeCycleError",
        "event": "failed update user monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update user monitor time to live error"
    }
