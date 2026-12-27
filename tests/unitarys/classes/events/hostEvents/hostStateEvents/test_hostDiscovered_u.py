"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostDiscovered import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostDiscovered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostDiscovered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostDiscovered
    target = HostTarget()
    mothers = (HostStateEvent,)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "hostStateEvent",
        "event": "host discovered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host discovered event",
        "classDescription": "class contained all basic information/functinality of a host discovered event"
    }
