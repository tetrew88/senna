"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostReachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostReachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostReachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostReachable
    target = HostTarget()
    mothers = (HostStateEvent,)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "hostStateEvent",
        "event": "host reachable",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host reachable event",
        "classDescription": "class contained all basic information/functinality of a host reachable event"
    }