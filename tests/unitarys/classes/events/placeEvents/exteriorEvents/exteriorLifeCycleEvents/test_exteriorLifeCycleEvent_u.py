"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorLifeCycleEvent
    target = ExteriorTarget()
    mothers = (PlaceLifeCycleEvent, ExteriorEvent)
    defaultValues = {
        "eventType": "exteriorLifeCycleEvent",
        "event": "exterior life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior life cycle event",
        "classDescription": "class contained all basic information/functinality of an exterior life cycle event"
    }