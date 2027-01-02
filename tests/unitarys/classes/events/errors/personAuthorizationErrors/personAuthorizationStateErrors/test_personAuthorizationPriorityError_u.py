"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationPriorityError
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "personAuthorizationStateError",
        "event": "person authorization priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person authorization priority error",
        "classDescription": "class contained all basic information/functinality of a person authorization priority error"
    }
