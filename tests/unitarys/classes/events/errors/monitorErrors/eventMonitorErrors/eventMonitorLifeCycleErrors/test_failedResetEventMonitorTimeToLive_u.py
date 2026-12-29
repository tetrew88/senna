"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedResetEventMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetEventMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetEventMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetEventMonitorTimeToLive
    target = EventMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, EventMonitorLifeCycleError)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleError",
        "event": "failed reset event monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset event monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset event monitor time to live error"
    }
