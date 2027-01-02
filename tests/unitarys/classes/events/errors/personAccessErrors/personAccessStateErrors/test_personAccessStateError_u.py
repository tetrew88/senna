"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.personAccessStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessStateError
    target = PersonAccessTarget()
    mothers = (ClassStateError, PersonAccessError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personAccessStateError",
        "event": "person access state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access state error",
        "classDescription": "class contained all basic information/functinality of all person access state error of the core"
    }
