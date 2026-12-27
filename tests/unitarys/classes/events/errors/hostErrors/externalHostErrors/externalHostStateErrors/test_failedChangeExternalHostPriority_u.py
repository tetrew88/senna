"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedChangeExternalHostPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeExternalHostPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeExternalHostPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeExternalHostPriority
    target = ExternalHostTarget()
    mothers = (FailedChangeHostPriority, ExternalHostStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "externalHostStateError",
        "event": "failed change external host priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change external host priority error",
        "classDescription": "class contained all basic information/functinality of a failed change external host priority error"
    }
