"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileActiveError
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileStateError",
        "event": "domicile active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of domicile active error",
        "classDescription": "class contained all basic information/functinality of a domicile active error"
    }