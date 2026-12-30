"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceError
    target = PlaceTarget()
    mothers = (PlaceEvent, ClassError)
    defaultValues = {
        "eventType": "placeError",
        "event": "place error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place error",
        "classDescription": "class contained all basic information/functinality of all place error of the core"
    }