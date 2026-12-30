"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorUnregistered
    target = DomicileMonitorTarget()
    mothers = (MonitorUnregistered, DomicileMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "domicileMonitorStorageEvent",
        "event": "domicile monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor unregistered event"
    }