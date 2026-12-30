"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.placeAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceAccessDenied
    target = PlaceTarget()
    mothers = (PlaceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "placeAccessError",
        "event": "place access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of place access denied error",
        "classDescription": "class contained all basic information/functinality of a place access denied error"
    }