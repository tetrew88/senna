"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedDisableEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedDisableMonitor, EventMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventMonitorStateError",
        "event": "failed disable event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable event monitor error"
    }
