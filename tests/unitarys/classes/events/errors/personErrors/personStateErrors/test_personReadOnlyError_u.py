"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.personReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonReadOnlyError
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personStateError",
        "event": "person read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of person read only error",
        "classDescription": "class contained all basic information/functinality of a person read only error"
    }
