"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorOperationErrors.exteriorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorOperationError
    target = ExteriorTarget()
    mothers = (PlaceOperationError, ExteriorOperationEvent, ExteriorError)
    defaultValues = {
        "placeAction": "",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "exteriorOperationError",
        "event": "exterior operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior operation error",
        "classDescription": "class contained all basic information/functinality of all exterior operation error of the core"
    }