"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostActivated
    target = SennaHostTarget()
    mothers = (HostActivated, SennaHostStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaHostStateEvent",
        "event": "senna host activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host activated event",
        "classDescription": "class contained all basic information/functinality of a senna host activated event"
    }
