"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorSaved
    target = DomicileMonitorTarget()
    mothers = (MonitorSaved, DomicileMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "domicileMonitorStorageEvent",
        "event": "domicile monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor saved event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor saved event"
    }