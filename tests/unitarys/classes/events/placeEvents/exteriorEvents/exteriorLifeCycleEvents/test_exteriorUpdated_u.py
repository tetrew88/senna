"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorUpdated
    target = ExteriorTarget()
    mothers = (PlaceUpdated, ExteriorLifeCycleEvent)
    defaultValues = {
        "eventType": "exteriorLifeCycleEvent",
        "event": "exterior updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior updated event",
        "classDescription": "class contained all basic information/functinality of an exterior updated event"
    }