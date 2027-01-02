"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.personAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessError
    target = PersonTarget()
    mothers = (ClassAccessError, PersonError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personAccessError",
        "event": "person access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person access error",
        "classDescription": "class contained all basic information/functinality of all person access error of the core"
    }
