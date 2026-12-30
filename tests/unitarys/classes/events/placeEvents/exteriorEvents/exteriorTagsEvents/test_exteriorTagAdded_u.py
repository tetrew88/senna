"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorTagsEvents.exteriorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorTagAdded
    target = ExteriorTarget()
    mothers = (PlaceTagAdded, ExteriorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "exteriorTagsEvent",
        "event": "exterior tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior tag added event",
        "classDescription": "class contained all basic information/functinality of an exterior tag added event"
    }