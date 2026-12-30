"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.placeLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceLifeCycleError
    target = PlaceTarget()
    mothers = (ClassLifeCycleError, PlaceError)
    defaultValues = {
        "eventType": "placeLifeCycleError",
        "event": "place life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place life cycle error",
        "classDescription": "class contained all basic information/functinality of all place life cycle error of the core"
    }