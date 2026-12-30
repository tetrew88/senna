"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceTagAdded
    target = PlaceTarget()
    mothers = (PlaceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "placeTagsEvent",
        "event": "place tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place tag added event",
        "classDescription": "class contained all basic information/functinality of a place tag added event"
    }