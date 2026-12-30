"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedCreateExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateExterior
    target = ExteriorTarget()
    mothers = (FailedCreatePlace, ExteriorLifeCycleError)
    defaultValues = {
        "eventType": "exteriorLifeCycleError",
        "event": "failed create exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create exterior error",
        "classDescription": "class contained all basic information/functinality of a failed create exterior error"
    }