"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostPriorityChanged
    target = SennaHostTarget()
    mothers = (HostPriorityChanged, SennaHostStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "sennaHostStateEvent",
        "event": "senna host priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host priority changed event",
        "classDescription": "class contained all basic information/functinality of a senna host priority changed event"
    }
