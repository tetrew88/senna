"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.failedInspectEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedInspectMonitor, EventMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "eventMonitorAccessError",
        "event": "failed inspect event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect event monitor error"
    }
