"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostSlow import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostSlow_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostSlow

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostSlow
    target = SennaHostTarget()
    mothers = (HostSlow, SennaHostStateEvent)
    defaultValues = {
        "stateName": "hostResponseTime",
        "oldState": "",
        "newState": "",
        "eventType": "sennaHostStateEvent",
        "event": "senna host slow",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of senna host slow event",
        "classDescription": "class contained all basic information/functinality of a senna host slow event"
    }
