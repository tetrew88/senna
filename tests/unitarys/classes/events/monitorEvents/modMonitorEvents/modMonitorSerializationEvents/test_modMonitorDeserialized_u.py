"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorSerializationEvents.modMonitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorDeserialized
    target = ModMonitorTarget()
    mothers = (MonitorDeserialized, ModMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modMonitorSerializationEvent",
        "event": "mod monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a mod monitor deserialized event"
    }
