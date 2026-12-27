"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorSerializationEvents.monitorSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorSerialized
    target = MonitorTarget()
    mothers = (MonitorSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "monitorSerializationEvent",
        "event": "monitor serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor serialized event",
        "classDescription": "class contained all basic information/functinality of a monitor serialized event"
    }
