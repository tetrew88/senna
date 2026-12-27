"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostLost import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostLost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostLost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostLost
    target = ExternalHostTarget()
    mothers = (HostLost, ExternalHostStateEvent)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "externalHostStateEvent",
        "event": "external host lost",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host lost event",
        "classDescription": "class contained all basic information/functinality of an external host lost event"
    }
