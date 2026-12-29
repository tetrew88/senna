"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedResetModMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetModMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetModMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetModMonitorTimeToLive
    target = ModMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, ModMonitorLifeCycleError)
    defaultValues = {
        "eventType": "modMonitorLifeCycleError",
        "event": "failed reset mod monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset mod monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset mod monitor time to live error"
    }
