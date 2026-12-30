"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceModificationDenied
    target = PlaceTarget()
    mothers = (PlaceStateEvent,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "placeStateEvent",
        "event": "place modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of place modification denied event",
        "classDescription": "class contained all basic information/functinality of a place modification denied event"
    }