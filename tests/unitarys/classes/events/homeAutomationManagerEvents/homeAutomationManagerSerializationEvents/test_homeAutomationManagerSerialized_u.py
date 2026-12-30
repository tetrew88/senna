"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerSerializationEvents.homeAutomationManagerSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerSerialized
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationManagerSerializationEvent",
        "event": "home automation manager serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager serialized event",
        "classDescription": "class contained all basic information/functinality of a home automation manager serialized event"
    }