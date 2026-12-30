"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.placeExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceExpiredError
    target = PlaceTarget()
    mothers = (PlaceLifeCycleError,)
    defaultValues = {
        "eventType": "placeLifeCycleError",
        "event": "place expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of place expired error",
        "classDescription": "class contained all basic information/functinality of a place expired error"
    }