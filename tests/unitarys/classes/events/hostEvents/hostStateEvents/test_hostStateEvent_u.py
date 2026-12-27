"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostStateEvent
    target = HostTarget()
    mothers = (ClassStateEvent, HostEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "hostStateEvent",
        "event": "host state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host state event",
        "classDescription": "class contained all basic information/functinality of a host state event"
    }
