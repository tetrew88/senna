"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeTypeChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeTypeChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceTypeChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceTypeChanged
    target = PlaceTarget()
    mothers = (PlaceOperationEvent,)
    defaultValues = {
        "placeAction": "changeType",
        "placeAttributeName": "placeType",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationEvent",
        "event": "place type changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place type changed event",
        "classDescription": "class contained all basic information/functinality of a place type changed event"
    }