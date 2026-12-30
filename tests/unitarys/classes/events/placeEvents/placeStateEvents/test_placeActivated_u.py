"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceActivated
    target = PlaceTarget()
    mothers = (PlaceStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeStateEvent",
        "event": "place activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place activated event",
        "classDescription": "class contained all basic information/functinality of a place activated event"
    }