"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.failedInspectProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedInspectMonitor, ProcessMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "processMonitorAccessError",
        "event": "failed inspect process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect process monitor error"
    }
