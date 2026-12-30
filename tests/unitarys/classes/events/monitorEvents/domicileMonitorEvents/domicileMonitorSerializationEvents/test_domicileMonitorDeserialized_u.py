"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorSerializationEvents.domicileMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorDeserialized
    target = DomicileMonitorTarget()
    mothers = (MonitorDeserialized, DomicileMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileMonitorSerializationEvent",
        "event": "domicile monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor deserialized event"
    }