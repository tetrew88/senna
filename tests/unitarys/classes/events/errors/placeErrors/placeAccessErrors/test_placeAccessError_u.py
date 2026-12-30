"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.placeAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceAccessError
    target = PlaceTarget()
    mothers = (ClassAccessError, PlaceError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "placeAccessError",
        "event": "place access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of place access error",
        "classDescription": "class contained all basic information/functinality of all place access error of the core"
    }