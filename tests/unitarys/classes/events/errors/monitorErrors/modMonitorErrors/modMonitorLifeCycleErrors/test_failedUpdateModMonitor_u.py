"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.failedUpdateModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModMonitor
    target = ModMonitorTarget()
    mothers = (FailedUpdateMonitor, ModMonitorLifeCycleError)
    defaultValues = {
        "eventType": "modMonitorLifeCycleError",
        "event": "failed update mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update mod monitor error"
    }
