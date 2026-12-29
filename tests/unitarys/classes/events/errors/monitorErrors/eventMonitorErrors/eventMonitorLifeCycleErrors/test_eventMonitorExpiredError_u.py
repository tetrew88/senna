"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.eventMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorExpiredError
    target = EventMonitorTarget()
    mothers = (MonitorExpiredError, EventMonitorLifeCycleError)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleError",
        "event": "event monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of event monitor expired error",
        "classDescription": "class contained all basic information/functinality of an event monitor expired error"
    }
