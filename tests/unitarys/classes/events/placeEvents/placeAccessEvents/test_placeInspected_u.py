"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeAccessEvents.placeInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceInspected
    target = PlaceTarget()
    mothers = (PlaceAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "placeAccessEvent",
        "event": "place inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place inspected event",
        "classDescription": "class contained all basic information/functinality of a place inspected event"
    }