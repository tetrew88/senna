"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedCheckPersonAccessConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPersonAccessConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonAccessConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPersonAccessConformity
    target = PersonAccessTarget()
    mothers = (PersonAccessStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAccessStateError",
        "event": "failed check person access conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person access conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check person access conformity error"
    }
