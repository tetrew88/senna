"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeLifeCycleErrors.failedClonePlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedClonePlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedClonePlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedClonePlace
    target = PlaceTarget()
    mothers = (PlaceLifeCycleError,)
    defaultValues = {
        "eventType": "placeLifeCycleError",
        "event": "failed clone place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone place error",
        "classDescription": "class contained all basic information/functinality of a failed clone place error"
    }