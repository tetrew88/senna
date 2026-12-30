"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedInitializeExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeExterior
    target = ExteriorTarget()
    mothers = (FailedInitializePlace, ExteriorLifeCycleError)
    defaultValues = {
        "eventType": "exteriorLifeCycleError",
        "event": "failed initialize exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize exterior error",
        "classDescription": "class contained all basic information/functinality of a failed initialize exterior error"
    }