"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorTagsEvents.exteriorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorTagRemoved
    target = ExteriorTarget()
    mothers = (PlaceTagRemoved, ExteriorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "exteriorTagsEvent",
        "event": "exterior tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior tag removed event",
        "classDescription": "class contained all basic information/functinality of an exterior tag removed event"
    }