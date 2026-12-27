"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostLocked
    target = SennaHostTarget()
    mothers = (HostLocked, SennaHostStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaHostStateEvent",
        "event": "senna host locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host locked event",
        "classDescription": "class contained all basic information/functinality of a senna host locked event"
    }
