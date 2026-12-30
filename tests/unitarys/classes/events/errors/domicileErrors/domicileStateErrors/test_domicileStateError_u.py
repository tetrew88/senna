"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileStateError
    target = DomicileTarget()
    mothers = (ClassStateError, DomicileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "domicileStateError",
        "event": "domicile state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile state error",
        "classDescription": "class contained all basic information/functinality of all domicile state error of the core"
    }