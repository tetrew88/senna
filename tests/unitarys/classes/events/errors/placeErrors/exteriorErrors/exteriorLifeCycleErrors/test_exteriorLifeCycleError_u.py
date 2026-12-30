"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.exteriorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorLifeCycleError
    target = ExteriorTarget()
    mothers = (PlaceLifeCycleError, ExteriorError)
    defaultValues = {
        "eventType": "exteriorLifeCycleError",
        "event": "exterior life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of exterior life cycle error",
        "classDescription": "class contained all basic information/functinality of all exterior life cycle error of the core"
    }