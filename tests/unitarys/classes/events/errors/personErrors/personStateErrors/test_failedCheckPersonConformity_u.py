"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedCheckPersonConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPersonConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPersonConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPersonConformity
    target = PersonTarget()
    mothers = (PersonStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "personStateError",
        "event": "failed check person conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check person conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check person conformity error"
    }
