"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorSaved
    target = MonitorTarget()
    mothers = (MonitorStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "monitorStorageEvent",
        "event": "monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor saved event",
        "classDescription": "class contained all basic information/functinality of a monitor saved event"
    }
