"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostDisabled
    target = SennaHostTarget()
    mothers = (HostDisabled, SennaHostStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaHostStateEvent",
        "event": "senna host disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host disabled event",
        "classDescription": "class contained all basic information/functinality of a senna host disabled event"
    }
