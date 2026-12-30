"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorAccessEvents.domicileMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorAccessEvent
    target = DomicileMonitorTarget()
    mothers = (MonitorAccessEvent, DomicileMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "domicileMonitorAccessEvent",
        "event": "domicile monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor access event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor access event"
    }