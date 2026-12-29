"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedUpdateEventMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventMonitorTimeToLive
    target = EventMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, EventMonitorLifeCycleError)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleError",
        "event": "failed update event monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update event monitor time to live error"
    }
