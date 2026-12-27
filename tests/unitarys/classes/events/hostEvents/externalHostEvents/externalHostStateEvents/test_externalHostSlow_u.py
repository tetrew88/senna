"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostSlow import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostSlow_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostSlow

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostSlow
    target = ExternalHostTarget()
    mothers = (HostSlow, ExternalHostStateEvent)
    defaultValues = {
        "stateName": "hostResponseTime",
        "oldState": "",
        "newState": "",
        "eventType": "externalHostStateEvent",
        "event": "external host slow",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of external host slow event",
        "classDescription": "class contained all basic information/functinality of an external host slow event"
    }
