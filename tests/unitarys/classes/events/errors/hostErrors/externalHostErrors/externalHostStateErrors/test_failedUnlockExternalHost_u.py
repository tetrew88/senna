"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedUnlockExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockExternalHost
    target = ExternalHostTarget()
    mothers = (FailedUnlockHost, ExternalHostStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalHostStateError",
        "event": "failed unlock external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock external host error",
        "classDescription": "class contained all basic information/functinality of a failed unlock external host error"
    }
