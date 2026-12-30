"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorAccessEvents.domicileMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorInspected
    target = DomicileMonitorTarget()
    mothers = (MonitorInspected, DomicileMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "domicileMonitorAccessEvent",
        "event": "domicile monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor inspected event"
    }