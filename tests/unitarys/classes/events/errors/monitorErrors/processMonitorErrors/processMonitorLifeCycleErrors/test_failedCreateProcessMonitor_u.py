"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedCreateProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedCreateMonitor, ProcessMonitorLifeCycleError)
    defaultValues = {
        "eventType": "processMonitorLifeCycleError",
        "event": "failed create process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create process monitor error"
    }
