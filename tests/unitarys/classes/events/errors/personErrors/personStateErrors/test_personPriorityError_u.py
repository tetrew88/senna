"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonPriorityError
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "personStateError",
        "event": "person priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person priority error",
        "classDescription": "class contained all basic information/functinality of a person priority error"
    }
