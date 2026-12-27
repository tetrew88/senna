"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorStorageEvent
    target = MonitorTarget()
    mothers = (ClassStorageEvent, MonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "monitorStorageEvent",
        "event": "monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor storage event",
        "classDescription": "class contained all basic information/functinality of a monitor storage event"
    }
