"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorAccessErrors.failedInspectSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedInspectMonitor, SystemMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "systemMonitorAccessError",
        "event": "failed inspect system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect system monitor error"
    }
