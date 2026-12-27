"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedUpdateSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedUpdateMonitor, SystemMonitorLifeCycleError)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleError",
        "event": "failed update system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update system monitor error"
    }
