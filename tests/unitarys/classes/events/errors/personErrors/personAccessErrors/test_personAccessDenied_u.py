"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.personAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessDenied
    target = PersonTarget()
    mothers = (PersonAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personAccessError",
        "event": "person access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of person access denied error",
        "classDescription": "class contained all basic information/functinality of a person access denied error"
    }
