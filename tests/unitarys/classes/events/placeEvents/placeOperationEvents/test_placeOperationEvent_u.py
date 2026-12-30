"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceOperationEvent
    target = PlaceTarget()
    mothers = (PlaceEvent,)
    defaultValues = {
        "placeAction": "",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "placeOperationEvent",
        "event": "place operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place operation event",
        "classDescription": "class contained all basic information/functinality of all place operation event of the core"
    }