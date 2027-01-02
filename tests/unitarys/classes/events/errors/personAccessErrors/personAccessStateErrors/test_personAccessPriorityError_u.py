"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessPriorityError
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "personAccessStateError",
        "event": "person access priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person access priority error",
        "classDescription": "class contained all basic information/functinality of a person access priority error"
    }
