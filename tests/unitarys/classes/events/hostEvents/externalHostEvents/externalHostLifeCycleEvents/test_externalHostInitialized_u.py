"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostInitialized
    target = ExternalHostTarget()
    mothers = (HostInitialized, ExternalHostLifeCycleEvent)
    defaultValues = {
        "eventType": "externalHostLifeCycleEvent",
        "event": "external host initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host initialized event",
        "classDescription": "class contained all basic information/functinality of an external host initialized event"
    }
