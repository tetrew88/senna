"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostUnreachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostUnreachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostUnreachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostUnreachable
    target = HostTarget()
    mothers = (HostStateEvent,)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "hostStateEvent",
        "event": "host unreachable",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of host unreachable event",
        "classDescription": "class contained all basic information/functinality of a host unreachable event"
    }