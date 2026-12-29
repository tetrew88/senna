"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorLifeCycleEvents.eventMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_eventMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = EventMonitorCloned
    target = EventMonitorTarget()
    mothers = (MonitorCloned, EventMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "eventMonitorLifeCycleEvent",
        "event": "event monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor cloned event",
        "classDescription": "class contained all basic information/functinality of an event monitor cloned event"
    }
