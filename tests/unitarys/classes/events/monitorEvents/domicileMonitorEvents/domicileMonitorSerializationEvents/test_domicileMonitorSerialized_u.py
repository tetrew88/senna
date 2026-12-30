"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorSerializationEvents.domicileMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorSerialized
    target = DomicileMonitorTarget()
    mothers = (MonitorSerialized, DomicileMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileMonitorSerializationEvent",
        "event": "domicile monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor serialized event"
    }