"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.exteriorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorExpiredError
    target = ExteriorTarget()
    mothers = (PlaceExpiredError, ExteriorLifeCycleError)
    defaultValues = {
        "eventType": "exteriorLifeCycleError",
        "event": "exterior expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of exterior expired error",
        "classDescription": "class contained all basic information/functinality of an exterior expired error"
    }