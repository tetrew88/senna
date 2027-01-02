"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.personAccessAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessAccessDenied
    target = PersonAccessTarget()
    mothers = (PersonAccessAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personAccessAccessError",
        "event": "person access access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of person access access denied error",
        "classDescription": "class contained all basic information/functinality of a person access access denied error"
    }
