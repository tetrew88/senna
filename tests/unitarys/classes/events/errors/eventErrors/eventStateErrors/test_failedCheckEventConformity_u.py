"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventStateErrors.failedCheckEventConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEventConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEventConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEventConformity
    target = EventTarget()
    mothers = (EventStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventStateError",
        "event": "failed check event conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check event conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check event conformity error"
    }
