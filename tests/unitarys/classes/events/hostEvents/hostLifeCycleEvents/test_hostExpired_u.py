"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostExpired
    target = HostTarget()
    mothers = (HostLifeCycleEvent,)
    defaultValues = {
        "eventType": "hostLifeCycleEvent",
        "event": "host expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host expired event",
        "classDescription": "class contained all basic information/functinality of a host expired event"
    }
