"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.personAuthorizationAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationAccessDenied
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personAuthorizationAccessError",
        "event": "person authorization access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of person authorization access denied error",
        "classDescription": "class contained all basic information/functinality of a person authorization access denied error"
    }
