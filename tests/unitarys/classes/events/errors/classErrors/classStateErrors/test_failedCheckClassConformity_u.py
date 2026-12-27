"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedCheckClassConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckClassConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckClassConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckClassConformity
    target = MainClassTarget()
    mothers = (ClassStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "classStateError",
        "event": "failed check class conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check class conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check class conformity error"
    }
