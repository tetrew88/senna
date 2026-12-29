"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.eventMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorOperationError
    target = EventMonitorTarget()
    mothers = (MonitorOperationError, EventMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "eventMonitorOperationError",
        "event": "event monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor operation error",
        "classDescription": "class contained all basic information/functinality of an event monitor operation error"
    }
