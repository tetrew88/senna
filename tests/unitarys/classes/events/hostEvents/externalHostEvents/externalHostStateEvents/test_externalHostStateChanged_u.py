"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostStateChanged
    target = ExternalHostTarget()
    mothers = (HostStateChanged, ExternalHostStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "externalHostStateEvent",
        "event": "external host state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host state changed event",
        "classDescription": "class contained all basic information/functinality of an external host state changed event"
    }
