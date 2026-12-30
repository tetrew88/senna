"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorOperationEvents.domicileMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorStarted
    target = DomicileMonitorTarget()
    mothers = (MonitorStarted, DomicileMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "domicileMonitorOperationEvent",
        "event": "domicile monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor started event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor started event"
    }