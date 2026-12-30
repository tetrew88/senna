"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.exteriorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorAccessError
    target = ExteriorTarget()
    mothers = (PlaceAccessError, ExteriorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "exteriorAccessError",
        "event": "exterior access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of exterior access error",
        "classDescription": "class contained all basic information/functinality of all exterior access error of the core"
    }