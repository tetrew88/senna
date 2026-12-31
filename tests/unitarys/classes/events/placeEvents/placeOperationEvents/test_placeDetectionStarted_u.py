"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeDetectionStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeDetectionStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceDetectionStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceDetectionStarted
    target = PlaceTarget()
    mothers = (PlaceOperationEvent,)
    defaultValues = {
        "placeAction": "start",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationEvent",
        "event": "place detection started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place detection started event",
        "classDescription": "class contained all basic information/functinality of a place detection started event"
    }