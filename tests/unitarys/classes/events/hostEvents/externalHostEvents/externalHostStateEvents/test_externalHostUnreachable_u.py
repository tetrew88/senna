"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostUnreachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostUnreachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostUnreachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostUnreachable
    target = ExternalHostTarget()
    mothers = (HostUnreachable, ExternalHostStateEvent)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "externalHostStateEvent",
        "event": "external host unreachable",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of external host unreachable event",
        "classDescription": "class contained all basic information/functinality of an external host unreachable event"
    }
