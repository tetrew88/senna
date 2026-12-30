"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeFilesChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeFilesChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceFilesChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceFilesChanged
    target = PlaceTarget()
    mothers = (PlaceOperationEvent,)
    defaultValues = {
        "placeAction": "changeFiles",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationEvent",
        "event": "place files changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place files changed event",
        "classDescription": "class contained all basic information/functinality of a place files changed event"
    }