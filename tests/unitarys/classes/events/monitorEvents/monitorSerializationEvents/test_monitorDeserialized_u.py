"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorSerializationEvents.monitorDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorDeserialized
    target = MonitorTarget()
    mothers = (MonitorSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "monitorSerializationEvent",
        "event": "monitor deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of monitor deserialized event",
        "classDescription": "class contained all basic information/functinality of a monitor deserialized event"
    }
