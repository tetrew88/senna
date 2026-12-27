"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostReachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostReachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostReachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostReachable
    target = ExternalHostTarget()
    mothers = (HostReachable, ExternalHostStateEvent)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "externalHostStateEvent",
        "event": "external host reachable",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host reachable event",
        "classDescription": "class contained all basic information/functinality of an external host reachable event"
    }
