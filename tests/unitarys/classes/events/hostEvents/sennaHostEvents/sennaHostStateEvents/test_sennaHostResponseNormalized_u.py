"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostResponseNormalized import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostResponseNormalized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostResponseNormalized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostResponseNormalized
    target = SennaHostTarget()
    mothers = (HostResponseNormalized, SennaHostStateEvent)
    defaultValues = {
        "stateName": "hostResponseTime",
        "oldState": "",
        "newState": "",
        "eventType": "sennaHostStateEvent",
        "event": "senna host response normalized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host response normalized event",
        "classDescription": "class contained all basic information/functinality of a senna host response normalized event"
    }
