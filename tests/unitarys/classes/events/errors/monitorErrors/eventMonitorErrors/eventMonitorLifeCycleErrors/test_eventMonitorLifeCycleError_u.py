"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.eventMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorLifeCycleError
    target = EventMonitorTarget()
    mothers = (MonitorLifeCycleError, EventMonitorError)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleError",
        "event": "event monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of an event monitor life cycle error"
    }
