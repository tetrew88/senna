"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceTagsEvent
    target = PlaceTarget()
    mothers = (ClassTagsEvent, PlaceEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "placeTagsEvent",
        "event": "place tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place tags event",
        "classDescription": "class contained all basic information/functinality of a place tags event"
    }