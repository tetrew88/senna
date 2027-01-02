"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeStateErrors.failedCheckChildModeConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckChildModeConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckChildModeConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckChildModeConformity
    target = ChildModeTarget()
    mothers = (ChildModeStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "childModeStateError",
        "event": "failed check child mode conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check child mode conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check child mode conformity error"
    }
