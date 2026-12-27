"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedCloneSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedCloneMonitor, SystemMonitorLifeCycleError)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleError",
        "event": "failed clone system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone system monitor error"
    }
