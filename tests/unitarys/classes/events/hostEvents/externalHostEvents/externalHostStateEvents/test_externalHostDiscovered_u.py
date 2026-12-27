"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostDiscovered import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostDiscovered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostDiscovered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostDiscovered
    target = ExternalHostTarget()
    mothers = (HostDiscovered, ExternalHostStateEvent)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "externalHostStateEvent",
        "event": "external host discovered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host discovered event",
        "classDescription": "class contained all basic information/functinality of an external host discovered event"
    }
