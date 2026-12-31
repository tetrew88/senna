"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeDetectionEnded import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeDetectionEnded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceDetectionEnded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceDetectionEnded
    target = PlaceTarget()
    mothers = (PlaceOperationEvent,)
    defaultValues = {
        "placeAction": "end",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationEvent",
        "event": "place detection ended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place detection ended event",
        "classDescription": "class contained all basic information/functinality of a place detection ended event"
    }