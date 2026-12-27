"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostLost import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostLost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostLost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostLost
    target = HostTarget()
    mothers = (HostStateEvent,)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "hostStateEvent",
        "event": "host lost",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host lost event",
        "classDescription": "class contained all basic information/functinality of a host lost event"
    }
