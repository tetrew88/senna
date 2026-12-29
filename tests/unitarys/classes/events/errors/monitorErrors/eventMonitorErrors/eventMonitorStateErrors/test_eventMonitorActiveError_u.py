"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorActiveError
    target = EventMonitorTarget()
    mothers = (MonitorActiveError, EventMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventMonitorStateError",
        "event": "event monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of event monitor active error",
        "classDescription": "class contained all basic information/functinality of an event monitor active error"
    }
