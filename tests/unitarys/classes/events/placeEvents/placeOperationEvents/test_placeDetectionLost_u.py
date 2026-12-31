"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeDetectionLost import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeDetectionLost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceDetectionLost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceDetectionLost
    target = PlaceTarget()
    mothers = (PlaceOperationEvent,)
    defaultValues = {
        "placeAction": "lose",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationEvent",
        "event": "place detection lost",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place detection lost event",
        "classDescription": "class contained all basic information/functinality of a place detection lost event"
    }