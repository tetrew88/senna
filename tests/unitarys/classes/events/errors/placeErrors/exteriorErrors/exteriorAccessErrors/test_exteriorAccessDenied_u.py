"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorAccessErrors.exteriorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorAccessDenied
    target = ExteriorTarget()
    mothers = (PlaceAccessDenied, ExteriorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "exteriorAccessError",
        "event": "exterior access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of exterior access denied error",
        "classDescription": "class contained all basic information/functinality of an exterior access denied error"
    }