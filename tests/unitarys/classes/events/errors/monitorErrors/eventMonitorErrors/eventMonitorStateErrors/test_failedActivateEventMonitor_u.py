"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedActivateEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedActivateMonitor, EventMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventMonitorStateError",
        "event": "failed activate event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate event monitor error"
    }
