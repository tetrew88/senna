"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationReadOnlyError
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAuthorizationStateError",
        "event": "person authorization read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person authorization read only error",
        "classDescription": "class contained all basic information/functinality of a person authorization read only error"
    }
