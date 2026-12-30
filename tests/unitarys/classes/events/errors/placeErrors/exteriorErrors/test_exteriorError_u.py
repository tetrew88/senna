"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorError
    target = ExteriorTarget()
    mothers = (ExteriorEvent, PlaceError)
    defaultValues = {
        "eventType": "exteriorError",
        "event": "exterior error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior error",
        "classDescription": "class contained all basic information/functinality of all exterior error of the core"
    }