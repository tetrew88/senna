"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedCheckPersonAuthorizationConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPersonAuthorizationConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonAuthorizationConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPersonAuthorizationConformity
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAuthorizationStateError",
        "event": "failed check person authorization conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person authorization conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check person authorization conformity error"
    }
