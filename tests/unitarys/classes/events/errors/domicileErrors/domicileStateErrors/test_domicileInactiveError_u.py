"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileInactiveError
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileStateError",
        "event": "domicile inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of domicile inactive error",
        "classDescription": "class contained all basic information/functinality of a domicile inactive error"
    }