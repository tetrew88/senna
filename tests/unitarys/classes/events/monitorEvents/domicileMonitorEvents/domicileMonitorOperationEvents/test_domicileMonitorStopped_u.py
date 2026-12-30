"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorOperationEvents.domicileMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorStopped
    target = DomicileMonitorTarget()
    mothers = (MonitorStopped, DomicileMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "domicileMonitorOperationEvent",
        "event": "domicile monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor stopped event"
    }