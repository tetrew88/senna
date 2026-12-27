"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostSlow import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostSlow_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostSlow

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostSlow
    target = HostTarget()
    mothers = (HostStateEvent,)
    defaultValues = {
        "stateName": "hostResponseTime",
        "oldState": "",
        "newState": "",
        "eventType": "hostStateEvent",
        "event": "host slow",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of host slow event",
        "classDescription": "class contained all basic information/functinality of a host slow event"
    }