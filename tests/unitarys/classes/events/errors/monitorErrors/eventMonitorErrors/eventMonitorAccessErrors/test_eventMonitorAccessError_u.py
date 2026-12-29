"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.eventMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorAccessError
    target = EventMonitorTarget()
    mothers = (MonitorAccessError, EventMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "eventMonitorAccessError",
        "event": "event monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of event monitor access error",
        "classDescription": "class contained all basic information/functinality of an event monitor access error"
    }
