"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorStorageEvent
    target = DomicileMonitorTarget()
    mothers = (MonitorStorageEvent, DomicileMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "domicileMonitorStorageEvent",
        "event": "domicile monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor storage event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor storage event"
    }