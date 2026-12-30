"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedCreatePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreatePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreatePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreatePlace
    target = PlaceTarget()
    mothers = (PlaceLifeCycleError,)
    defaultValues = {
        "eventType": "placeLifeCycleError",
        "event": "failed create place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create place error",
        "classDescription": "class contained all basic information/functinality of a failed create place error"
    }