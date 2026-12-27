"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostLifeCycleEvent
    target = HostTarget()
    mothers = (ClassLifeCycleEvent, HostEvent)
    defaultValues = {
        "eventType": "hostLifeCycleEvent",
        "event": "host life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host life cycle event",
        "classDescription": "class contained all basic information/functinality of a host life cycle event"
    }
