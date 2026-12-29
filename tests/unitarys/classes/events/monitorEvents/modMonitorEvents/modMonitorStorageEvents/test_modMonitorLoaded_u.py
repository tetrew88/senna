"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorLoaded
    target = ModMonitorTarget()
    mothers = (MonitorLoaded, ModMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "modMonitorStorageEvent",
        "event": "mod monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a mod monitor loaded event"
    }
