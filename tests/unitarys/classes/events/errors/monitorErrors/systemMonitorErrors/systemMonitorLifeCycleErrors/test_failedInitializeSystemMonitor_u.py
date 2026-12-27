"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedInitializeSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedInitializeMonitor, SystemMonitorLifeCycleError)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleError",
        "event": "failed initialize system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize system monitor error"
    }
