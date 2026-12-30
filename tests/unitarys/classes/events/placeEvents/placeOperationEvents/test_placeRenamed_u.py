"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceRenamed
    target = PlaceTarget()
    mothers = (PlaceOperationEvent,)
    defaultValues = {
        "placeAction": "rename",
        "placeAttributeName": "placeName",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationEvent",
        "event": "place renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place renamed event",
        "classDescription": "class contained all basic information/functinality of a place renamed event"
    }