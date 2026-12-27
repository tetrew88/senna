"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedResetProcessMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetProcessMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetProcessMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetProcessMonitorTimeToLive
    target = ProcessMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, ProcessMonitorLifeCycleError)
    defaultValues = {
        "eventType": "processMonitorLifeCycleError",
        "event": "failed reset process monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset process monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset process monitor time to live error"
    }
