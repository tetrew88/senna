"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedUpdatePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePlace
    target = PlaceTarget()
    mothers = (PlaceLifeCycleError,)
    defaultValues = {
        "eventType": "placeLifeCycleError",
        "event": "failed update place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update place error",
        "classDescription": "class contained all basic information/functinality of a failed update place error"
    }