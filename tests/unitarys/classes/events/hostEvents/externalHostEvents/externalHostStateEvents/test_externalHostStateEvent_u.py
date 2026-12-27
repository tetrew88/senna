"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostStateEvent
    target = ExternalHostTarget()
    mothers = (HostStateEvent, ExternalHostEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "externalHostStateEvent",
        "event": "external host state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host state event",
        "classDescription": "class contained all basic information/functinality of an external host state event"
    }
