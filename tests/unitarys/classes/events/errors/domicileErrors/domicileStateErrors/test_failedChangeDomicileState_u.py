"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedChangeDomicileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeDomicileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeDomicileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeDomicileState
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "domicileStateError",
        "event": "failed change domicile state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change domicile state error",
        "classDescription": "class contained all basic information/functinality of a failed change domicile state error"
    }