"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeMeasureChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMeasureChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMeasureChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMeasureChanged
    target = PlaceTarget()
    mothers = (PlaceOperationEvent,)
    defaultValues = {
        "placeAction": "change",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationEvent",
        "event": "place measure changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place measure changed event",
        "classDescription": "class contained all basic information/functinality of a place measure changed event"
    }