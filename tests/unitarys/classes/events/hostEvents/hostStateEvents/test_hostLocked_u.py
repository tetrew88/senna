"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostLocked
    target = HostTarget()
    mothers = (HostStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "hostStateEvent",
        "event": "host locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host locked event",
        "classDescription": "class contained all basic information/functinality of a host locked event"
    }
