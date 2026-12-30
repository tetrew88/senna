"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.failedInspectPlace import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectPlace_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectPlace

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectPlace
    target = PlaceTarget()
    mothers = (PlaceAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "placeAccessError",
        "event": "failed inspect place",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect place error",
        "classDescription": "class contained all basic information/functinality of a failed inspect place error"
    }