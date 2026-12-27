"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostUnlocked
    target = HostTarget()
    mothers = (HostStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "hostStateEvent",
        "event": "host unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host unlocked event",
        "classDescription": "class contained all basic information/functinality of a host unlocked event"
    }
