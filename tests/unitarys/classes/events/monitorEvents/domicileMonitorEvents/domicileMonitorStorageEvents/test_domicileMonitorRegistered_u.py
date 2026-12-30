"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorRegistered
    target = DomicileMonitorTarget()
    mothers = (MonitorRegistered, DomicileMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "domicileMonitorStorageEvent",
        "event": "domicile monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor registered event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor registered event"
    }