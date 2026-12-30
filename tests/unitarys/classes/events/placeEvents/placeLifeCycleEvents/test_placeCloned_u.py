"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeCloned import *
from tests.commons.commonOperationTests_u import *

class Test_placeCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the PlaceCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = PlaceCloned
    target = PlaceTarget()
    mothers = (PlaceLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "placeLifeCycleEvent",
        "event": "place cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place cloned event",
        "classDescription": "class contained all basic information/functinality of a place cloned event"
    }