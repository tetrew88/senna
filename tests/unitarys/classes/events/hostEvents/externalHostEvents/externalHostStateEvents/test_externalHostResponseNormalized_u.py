"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostResponseNormalized import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostResponseNormalized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostResponseNormalized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostResponseNormalized
    target = ExternalHostTarget()
    mothers = (HostResponseNormalized, ExternalHostStateEvent)
    defaultValues = {
        "stateName": "hostResponseTime",
        "oldState": "",
        "newState": "",
        "eventType": "externalHostStateEvent",
        "event": "external host response normalized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host response normalized event",
        "classDescription": "class contained all basic information/functinality of an external host response normalized event"
    }
