"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedUpdateExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExterior
    target = ExteriorTarget()
    mothers = (FailedUpdatePlace, ExteriorLifeCycleError)
    defaultValues = {
        "eventType": "exteriorLifeCycleError",
        "event": "failed update exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update exterior error",
        "classDescription": "class contained all basic information/functinality of a failed update exterior error"
    }