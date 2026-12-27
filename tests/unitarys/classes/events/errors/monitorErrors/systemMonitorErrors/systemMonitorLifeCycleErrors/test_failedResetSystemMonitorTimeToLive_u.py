"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedResetSystemMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetSystemMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetSystemMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetSystemMonitorTimeToLive
    target = SystemMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, SystemMonitorLifeCycleError)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleError",
        "event": "failed reset system monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset system monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset system monitor time to live error"
    }
