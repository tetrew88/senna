"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedChangeExternalHostState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeExternalHostState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeExternalHostState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeExternalHostState
    target = ExternalHostTarget()
    mothers = (FailedChangeHostState, ExternalHostStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "externalHostStateError",
        "event": "failed change external host state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change external host state error",
        "classDescription": "class contained all basic information/functinality of a failed change external host state error"
    }
