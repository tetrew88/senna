"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedInitializeEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedInitializeMonitor, EventMonitorLifeCycleError)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleError",
        "event": "failed initialize event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize event monitor error"
    }
