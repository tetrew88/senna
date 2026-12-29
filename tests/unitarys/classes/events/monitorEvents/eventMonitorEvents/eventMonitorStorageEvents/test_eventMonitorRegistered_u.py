"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStorageEvents.eventMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorRegistered
    target = EventMonitorTarget()
    mothers = (MonitorRegistered, EventMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "eventMonitorStorageEvent",
        "event": "event monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event monitor registered event",
        "classDescription": "class contained all basic information/functinality of an event monitor registered event"
    }
