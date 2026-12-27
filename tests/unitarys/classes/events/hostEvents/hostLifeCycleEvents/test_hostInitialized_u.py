"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostLifeCycleEvents.hostInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostInitialized
    target = HostTarget()
    mothers = (HostLifeCycleEvent,)
    defaultValues = {
        "eventType": "hostLifeCycleEvent",
        "event": "host initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host initialized event",
        "classDescription": "class contained all basic information/functinality of a host initialized event"
    }
