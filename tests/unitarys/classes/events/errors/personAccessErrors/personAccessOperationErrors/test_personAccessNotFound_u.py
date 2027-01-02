"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.personAccessNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessNotFound
    target = PersonAccessTarget()
    mothers = (PersonAccessOperationError,)
    defaultValues = {
        "personAccessAction": "search",
        "eventType": "personAccessOperationError",
        "event": "person access not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of person access not found error",
        "classDescription": "class contained all basic information/functinality of a person access not found error"
    }
