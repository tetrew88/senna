"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorStorageEvent
    target = EventMonitorTarget()
    mothers = (MonitorStorageEvent, EventMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "eventMonitorStorageEvent",
        "event": "event monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor storage event",
        "classDescription": "class contained all basic information/functinality of an event monitor storage event"
    }
