"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStateErrors.failedCheckBusConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckBusConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckBusConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckBusConformity
    target = BusTarget()
    mothers = (BusStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "busStateError",
        "event": "failed check bus conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check bus conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check bus conformity error"
    }
