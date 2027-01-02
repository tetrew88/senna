"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.personAccessAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessAccessError
    target = PersonAccessTarget()
    mothers = (ClassAccessError, PersonAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "personAccessAccessError",
        "event": "person access access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person access access error",
        "classDescription": "class contained all basic information/functinality of all person access access error of the core"
    }
