"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonStateError
    target = PersonTarget()
    mothers = (ClassStateError, PersonError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personStateError",
        "event": "person state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person state error",
        "classDescription": "class contained all basic information/functinality of all person state error of the core"
    }
