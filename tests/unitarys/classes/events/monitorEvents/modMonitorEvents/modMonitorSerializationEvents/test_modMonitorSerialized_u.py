"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorSerializationEvents.modMonitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMonitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMonitorSerialized
    target = ModMonitorTarget()
    mothers = (MonitorSerialized, ModMonitorSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "modMonitorSerializationEvent",
        "event": "mod monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a mod monitor serialized event"
    }
