"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerSerializationEvents.homeAutomationManagerDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerDeserialized
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationManagerSerializationEvent",
        "event": "home automation manager deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager deserialized event",
        "classDescription": "class contained all basic information/functinality of a home automation manager deserialized event"
    }