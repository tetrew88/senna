"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedCloneExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneExterior
    target = ExteriorTarget()
    mothers = (FailedClonePlace, ExteriorLifeCycleError)
    defaultValues = {
        "eventType": "exteriorLifeCycleError",
        "event": "failed clone exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone exterior error",
        "classDescription": "class contained all basic information/functinality of a failed clone exterior error"
    }