"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedCreateEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedCreateMonitor, EventMonitorLifeCycleError)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleError",
        "event": "failed create event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed create event monitor error"
    }
