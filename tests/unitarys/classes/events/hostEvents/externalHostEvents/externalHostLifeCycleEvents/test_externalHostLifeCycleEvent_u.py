"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostLifeCycleEvent
    target = ExternalHostTarget()
    mothers = (HostLifeCycleEvent, ExternalHostEvent)
    defaultValues = {
        "eventType": "externalHostLifeCycleEvent",
        "event": "external host life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host life cycle event",
        "classDescription": "class contained all basic information/functinality of an external host life cycle event"
    }
