"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorStorageEvents.domicileMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorLoaded
    target = DomicileMonitorTarget()
    mothers = (MonitorLoaded, DomicileMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "domicileMonitorStorageEvent",
        "event": "domicile monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor loaded event"
    }