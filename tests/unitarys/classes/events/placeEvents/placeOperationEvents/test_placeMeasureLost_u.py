"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeMeasureLost import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMeasureLost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMeasureLost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMeasureLost
    target = PlaceTarget()
    mothers = (PlaceOperationEvent,)
    defaultValues = {
        "placeAction": "lose",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationEvent",
        "event": "place measure lost",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place measure lost event",
        "classDescription": "class contained all basic information/functinality of a place measure lost event"
    }