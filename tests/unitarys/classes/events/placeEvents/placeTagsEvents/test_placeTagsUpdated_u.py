"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceTagsUpdated
    target = PlaceTarget()
    mothers = (PlaceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "placeTagsEvent",
        "event": "place tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place tags updated event",
        "classDescription": "class contained all basic information/functinality of a place tags updated event"
    }