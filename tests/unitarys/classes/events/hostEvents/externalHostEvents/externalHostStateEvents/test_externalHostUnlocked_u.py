"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostUnlocked
    target = ExternalHostTarget()
    mothers = (HostUnlocked, ExternalHostStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalHostStateEvent",
        "event": "external host unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host unlocked event",
        "classDescription": "class contained all basic information/functinality of an external host unlocked event"
    }
