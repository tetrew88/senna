"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorUpdated
    target = EventMonitorTarget()
    mothers = (MonitorUpdated, EventMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "eventMonitorLifeCycleEvent",
        "event": "event monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor updated event",
        "classDescription": "class contained all basic information/functinality of an event monitor updated event"
    }
