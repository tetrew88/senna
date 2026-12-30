"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorEvent
    target = ExteriorTarget()
    mothers = (PlaceEvent,)
    defaultValues = {
        "eventType": "exteriorEvent",
        "event": "exterior event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior event",
        "classDescription": "class contained all basic information/functinality of all exterior event of the core"
    }