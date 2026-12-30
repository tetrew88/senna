"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorInitialized
    target = ExteriorTarget()
    mothers = (PlaceInitialized, ExteriorLifeCycleEvent)
    defaultValues = {
        "eventType": "exteriorLifeCycleEvent",
        "event": "exterior initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior initialized event",
        "classDescription": "class contained all basic information/functinality of an exterior initialized event"
    }