"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorCreated
    target = ExteriorTarget()
    mothers = (PlaceCreated, ExteriorLifeCycleEvent)
    defaultValues = {
        "eventType": "exteriorLifeCycleEvent",
        "event": "exterior created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior created event",
        "classDescription": "class contained all basic information/functinality of an exterior created event"
    }