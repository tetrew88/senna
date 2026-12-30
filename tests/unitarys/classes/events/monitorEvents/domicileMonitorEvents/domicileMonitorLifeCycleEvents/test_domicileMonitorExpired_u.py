"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorExpired
    target = DomicileMonitorTarget()
    mothers = (MonitorExpired, DomicileMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleEvent",
        "event": "domicile monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor expired event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor expired event"
    }