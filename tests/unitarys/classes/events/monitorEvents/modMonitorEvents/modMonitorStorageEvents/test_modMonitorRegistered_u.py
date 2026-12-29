"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorStorageEvents.modMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorRegistered
    target = ModMonitorTarget()
    mothers = (MonitorRegistered, ModMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "modMonitorStorageEvent",
        "event": "mod monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor registered event",
        "classDescription": "class contained all basic information/functinality of a mod monitor registered event"
    }
