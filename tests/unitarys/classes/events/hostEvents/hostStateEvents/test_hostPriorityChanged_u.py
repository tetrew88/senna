"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPriorityChanged
    target = HostTarget()
    mothers = (HostStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "hostStateEvent",
        "event": "host priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host priority changed event",
        "classDescription": "class contained all basic information/functinality of a host priority changed event"
    }
