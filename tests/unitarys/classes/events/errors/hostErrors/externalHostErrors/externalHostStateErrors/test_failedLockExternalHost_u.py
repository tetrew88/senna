"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedLockExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockExternalHost
    target = ExternalHostTarget()
    mothers = (FailedLockHost, ExternalHostStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalHostStateError",
        "event": "failed lock external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock external host error",
        "classDescription": "class contained all basic information/functinality of a failed lock external host error"
    }
