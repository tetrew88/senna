"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorError
    target = EventMonitorTarget()
    mothers = (EventMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "eventMonitorError",
        "event": "event monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor error",
        "classDescription": "class contained all basic information/functinality of all event monitor error of the core"
    }
