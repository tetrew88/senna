"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorSerializationEvents.domicileMonitorSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorSerializationEvent
    target = DomicileMonitorTarget()
    mothers = (MonitorSerializationEvent, DomicileMonitorEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileMonitorSerializationEvent",
        "event": "domicile monitor serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor serialization event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor serialization event"
    }