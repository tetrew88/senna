"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorUnregistered
    target = EventMonitorTarget()
    mothers = (MonitorUnregistered, EventMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "eventMonitorStorageEvent",
        "event": "event monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of an event monitor unregistered event"
    }
