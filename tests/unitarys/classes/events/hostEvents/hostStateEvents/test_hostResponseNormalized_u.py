"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostStateEvents.hostResponseNormalized import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostResponseNormalized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostResponseNormalized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostResponseNormalized
    target = HostTarget()
    mothers = (HostStateEvent,)
    defaultValues = {
        "stateName": "hostResponseTime",
        "oldState": "",
        "newState": "",
        "eventType": "hostStateEvent",
        "event": "host response normalized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host response normalized event",
        "classDescription": "class contained all basic information/functinality of a host response normalized event"
    }