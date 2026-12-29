"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorReadOnlyError
    target = EventMonitorTarget()
    mothers = (MonitorReadOnlyError, EventMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventMonitorStateError",
        "event": "event monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of event monitor read only error",
        "classDescription": "class contained all basic information/functinality of an event monitor read only error"
    }
