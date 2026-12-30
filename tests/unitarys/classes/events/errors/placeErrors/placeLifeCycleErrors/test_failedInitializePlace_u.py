"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedInitializePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializePlace
    target = PlaceTarget()
    mothers = (PlaceLifeCycleError,)
    defaultValues = {
        "eventType": "placeLifeCycleError",
        "event": "failed initialize place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize place error",
        "classDescription": "class contained all basic information/functinality of a failed initialize place error"
    }