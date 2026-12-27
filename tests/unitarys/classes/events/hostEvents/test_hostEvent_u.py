"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostEvent
    target = HostTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "hostEvent",
        "event": "host event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host event",
        "classDescription": "class contained all basic information/functinality of all host event of the core"
    }
