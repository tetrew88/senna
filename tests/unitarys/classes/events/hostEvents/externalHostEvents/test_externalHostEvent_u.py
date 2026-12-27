"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostEvent
    target = ExternalHostTarget()
    mothers = (HostEvent,)
    defaultValues = {
        "eventType": "externalHostEvent",
        "event": "external host event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host event",
        "classDescription": "class contained all basic information/functinality of all external host event of the core"
    }
