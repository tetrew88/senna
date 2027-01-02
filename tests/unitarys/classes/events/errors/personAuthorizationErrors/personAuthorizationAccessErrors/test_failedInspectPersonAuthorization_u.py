"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.failedInspectPersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectPersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectPersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectPersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "personAuthorizationAccessError",
        "event": "failed inspect person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed inspect person authorization error"
    }
