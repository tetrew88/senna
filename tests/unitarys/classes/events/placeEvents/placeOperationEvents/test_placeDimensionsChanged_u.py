"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeDimensionsChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeDimensionsChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceDimensionsChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceDimensionsChanged
    target = PlaceTarget()
    mothers = (PlaceOperationEvent,)
    defaultValues = {
        "placeAction": "changeDimensions",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationEvent",
        "event": "place dimensions changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place dimensions changed event",
        "classDescription": "class contained all basic information/functinality of a place dimensions changed event"
    }