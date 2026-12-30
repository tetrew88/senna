"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorEvent
    target = DomicileMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "domicileMonitorEvent",
        "event": "domicile monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor event",
        "classDescription": "class contained all basic information/functinality of all domicile monitor event of the core"
    }