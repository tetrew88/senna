"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.failedCheckSystemComponentConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSystemComponentConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemComponentConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSystemComponentConformity
    target = SystemComponentTarget()
    mothers = (SystemComponentStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemComponentStateError",
        "event": "failed check system component conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system component conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check system component conformity error"
    }
