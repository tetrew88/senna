"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorSaved
    target = EventMonitorTarget()
    mothers = (MonitorSaved, EventMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "eventMonitorStorageEvent",
        "event": "event monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor saved event",
        "classDescription": "class contained all basic information/functinality of an event monitor saved event"
    }
