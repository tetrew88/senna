"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorLoaded
    target = EventMonitorTarget()
    mothers = (MonitorLoaded, EventMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "eventMonitorStorageEvent",
        "event": "event monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor loaded event",
        "classDescription": "class contained all basic information/functinality of an event monitor loaded event"
    }
