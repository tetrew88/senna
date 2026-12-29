"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorPriorityError
    target = EventMonitorTarget()
    mothers = (MonitorPriorityError, EventMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "eventMonitorStateError",
        "event": "event monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of event monitor priority error",
        "classDescription": "class contained all basic information/functinality of an event monitor priority error"
    }
