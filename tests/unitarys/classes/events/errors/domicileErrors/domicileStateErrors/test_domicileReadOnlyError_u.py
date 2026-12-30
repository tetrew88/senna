"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileReadOnlyError
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileStateError",
        "event": "domicile read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of domicile read only error",
        "classDescription": "class contained all basic information/functinality of a domicile read only error"
    }