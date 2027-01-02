"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.personAuthorizationAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationAccessError
    target = PersonAuthorizationTarget()
    mothers = (ClassAccessError, PersonAuthorizationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personAuthorizationAccessError",
        "event": "person authorization access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person authorization access error",
        "classDescription": "class contained all basic information/functinality of all person authorization access error of the core"
    }
