"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedUpdateModMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModMonitorTimeToLive
    target = ModMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, ModMonitorLifeCycleError)
    defaultValues = {
        "eventType": "modMonitorLifeCycleError",
        "event": "failed update mod monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update mod monitor time to live error"
    }
