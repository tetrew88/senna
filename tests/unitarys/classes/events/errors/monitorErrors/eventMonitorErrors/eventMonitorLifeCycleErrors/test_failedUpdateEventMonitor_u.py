"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedUpdateEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedUpdateMonitor, EventMonitorLifeCycleError)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleError",
        "event": "failed update event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update event monitor error"
    }
