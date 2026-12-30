"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueSerializationEvents.homeAutomationDeviceValueSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueSerialized
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "homeAutomationDeviceValueSerializationEvent",
        "event": "home automation device value serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value serialized event",
        "classDescription": "class contained all basic information/functinality of a home automation device value serialized event"
    }
