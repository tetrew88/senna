"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileUnlockedError
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileStateError",
        "event": "domicile unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of domicile unlocked error",
        "classDescription": "class contained all basic information/functinality of a domicile unlocked error"
    }