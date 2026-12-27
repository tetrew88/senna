"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedResetMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetMonitorTimeToLive
    target = MonitorTarget()
    mothers = (MonitorLifeCycleError,)
    defaultValues = {
        "eventType": "monitorLifeCycleError",
        "event": "failed reset monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset monitor time to live error"
    }
