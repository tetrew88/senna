"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostStateEvent
    target = SennaHostTarget()
    mothers = (HostStateEvent, SennaHostEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "sennaHostStateEvent",
        "event": "senna host state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host state event",
        "classDescription": "class contained all basic information/functinality of a senna host state event"
    }
