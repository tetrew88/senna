"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostStateChanged
    target = HostTarget()
    mothers = (HostStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "hostStateEvent",
        "event": "host state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host state changed event",
        "classDescription": "class contained all basic information/functinality of a host state changed event"
    }
