"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.failedInspectExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectExterior
    target = ExteriorTarget()
    mothers = (FailedInspectPlace, ExteriorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "exteriorAccessError",
        "event": "failed inspect exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect exterior error",
        "classDescription": "class contained all basic information/functinality of a failed inspect exterior error"
    }