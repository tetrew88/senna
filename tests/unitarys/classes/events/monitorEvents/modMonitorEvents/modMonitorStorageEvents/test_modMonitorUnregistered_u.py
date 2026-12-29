"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorUnregistered
    target = ModMonitorTarget()
    mothers = (MonitorUnregistered, ModMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "modMonitorStorageEvent",
        "event": "mod monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a mod monitor unregistered event"
    }
