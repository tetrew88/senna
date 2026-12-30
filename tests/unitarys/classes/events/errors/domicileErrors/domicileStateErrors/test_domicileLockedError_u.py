"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileLockedError
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileStateError",
        "event": "domicile locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of domicile locked error",
        "classDescription": "class contained all basic information/functinality of a domicile locked error"
    }