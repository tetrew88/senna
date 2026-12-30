"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorLifeCycleEvent
    target = DomicileMonitorTarget()
    mothers = (MonitorLifeCycleEvent, DomicileMonitorEvent)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleEvent",
        "event": "domicile monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor life cycle event"
    }