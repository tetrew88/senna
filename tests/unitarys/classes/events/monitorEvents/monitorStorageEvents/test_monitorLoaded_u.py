"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorStorageEvents.monitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorLoaded
    target = MonitorTarget()
    mothers = (MonitorStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "monitorStorageEvent",
        "event": "monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a monitor loaded event"
    }
