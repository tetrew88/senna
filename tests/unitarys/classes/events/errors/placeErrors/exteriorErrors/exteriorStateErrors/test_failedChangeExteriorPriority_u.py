"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedChangeExteriorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeExteriorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeExteriorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeExteriorPriority
    target = ExteriorTarget()
    mothers = (FailedChangePlacePriority, ExteriorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "exteriorStateError",
        "event": "failed change exterior priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change exterior priority error",
        "classDescription": "class contained all basic information/functinality of a failed change exterior priority error"
    }