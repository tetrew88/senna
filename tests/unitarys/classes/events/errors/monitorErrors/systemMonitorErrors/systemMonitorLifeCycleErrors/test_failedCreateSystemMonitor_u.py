"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorLifeCycleErrors.failedCreateSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedCreateMonitor, SystemMonitorLifeCycleError)
    defaultValues = {
        "eventType": "systemMonitorLifeCycleError",
        "event": "failed create system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create system monitor error"
    }
