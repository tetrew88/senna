"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedUpdateSystemMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemMonitorTimeToLive
    target = SystemMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, SystemMonitorLifeCycleError)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleError",
        "event": "failed update system monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update system monitor time to live error"
    }
