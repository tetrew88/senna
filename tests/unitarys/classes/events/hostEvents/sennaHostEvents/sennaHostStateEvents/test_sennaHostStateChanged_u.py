"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostStateChanged
    target = SennaHostTarget()
    mothers = (HostStateChanged, SennaHostStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "sennaHostStateEvent",
        "event": "senna host state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host state changed event",
        "classDescription": "class contained all basic information/functinality of a senna host state changed event"
    }
