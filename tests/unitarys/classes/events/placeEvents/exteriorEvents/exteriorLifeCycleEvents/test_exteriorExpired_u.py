"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorExpired
    target = ExteriorTarget()
    mothers = (PlaceExpired, ExteriorLifeCycleEvent)
    defaultValues = {
        "eventType": "exteriorLifeCycleEvent",
        "event": "exterior expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior expired event",
        "classDescription": "class contained all basic information/functinality of an exterior expired event"
    }