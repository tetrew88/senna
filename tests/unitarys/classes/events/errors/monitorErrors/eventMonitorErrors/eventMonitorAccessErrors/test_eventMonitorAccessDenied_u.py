"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.eventMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorAccessDenied
    target = EventMonitorTarget()
    mothers = (MonitorAccessDenied, EventMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "eventMonitorAccessError",
        "event": "event monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of event monitor access denied error",
        "classDescription": "class contained all basic information/functinality of an event monitor access denied error"
    }
