"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorLifeCycleErrors.failedResetUserMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetUserMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetUserMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetUserMonitorTimeToLive
    target = UserMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, UserMonitorLifeCycleError)
    defaultValues = {
        "eventType": "userMonitorLifeCycleError",
        "event": "failed reset user monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset user monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset user monitor time to live error"
    }
