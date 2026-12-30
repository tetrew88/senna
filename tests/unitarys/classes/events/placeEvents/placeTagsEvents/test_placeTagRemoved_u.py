"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceTagRemoved
    target = PlaceTarget()
    mothers = (PlaceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "placeTagsEvent",
        "event": "place tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place tag removed event",
        "classDescription": "class contained all basic information/functinality of a place tag removed event"
    }