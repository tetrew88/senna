"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorLifeCycleErrors.failedUpdateMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMonitorTimeToLive
    target = MonitorTarget()
    mothers = (MonitorLifeCycleError,)
    defaultValues = {
        "eventType": "monitorLifeCycleError",
        "event": "failed update monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update monitor time to live error"
    }
