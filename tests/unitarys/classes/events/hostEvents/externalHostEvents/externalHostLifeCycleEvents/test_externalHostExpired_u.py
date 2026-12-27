"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostExpired
    target = ExternalHostTarget()
    mothers = (HostExpired, ExternalHostLifeCycleEvent)
    defaultValues = {
        "eventType": "externalHostLifeCycleEvent",
        "event": "external host expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host expired event",
        "classDescription": "class contained all basic information/functinality of an external host expired event"
    }
