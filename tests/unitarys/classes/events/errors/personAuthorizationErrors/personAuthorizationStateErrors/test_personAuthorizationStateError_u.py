"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationStateError
    target = PersonAuthorizationTarget()
    mothers = (ClassStateError, PersonAuthorizationError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personAuthorizationStateError",
        "event": "person authorization state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization state error",
        "classDescription": "class contained all basic information/functinality of all person authorization state error of the core"
    }
