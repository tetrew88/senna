"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceStateErrors.failedCheckInterfaceConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckInterfaceConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckInterfaceConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckInterfaceConformity
    target = InterfaceTarget()
    mothers = (InterfaceStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "interfaceStateError",
        "event": "failed check interface conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check interface conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check interface conformity error"
    }
