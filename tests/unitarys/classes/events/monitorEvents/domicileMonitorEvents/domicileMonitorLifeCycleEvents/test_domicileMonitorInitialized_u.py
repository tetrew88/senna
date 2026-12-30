"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorLifeCycleEvents.domicileMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorInitialized
    target = DomicileMonitorTarget()
    mothers = (MonitorInitialized, DomicileMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleEvent",
        "event": "domicile monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor initialized event"
    }