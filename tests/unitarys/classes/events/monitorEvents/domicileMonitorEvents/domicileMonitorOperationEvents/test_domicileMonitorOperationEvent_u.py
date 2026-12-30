"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorOperationEvents.domicileMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorOperationEvent
    target = DomicileMonitorTarget()
    mothers = (MonitorOperationEvent, DomicileMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "domicileMonitorOperationEvent",
        "event": "domicile monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor operation event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor operation event"
    }