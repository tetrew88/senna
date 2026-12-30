"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeAccessEvents.placeAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceAccessEvent
    target = PlaceTarget()
    mothers = (ClassAccessEvent, PlaceEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "placeAccessEvent",
        "event": "place access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place access event",
        "classDescription": "class contained all basic information/functinality of a place access event"
    }