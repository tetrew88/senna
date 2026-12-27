"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedDisableExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableExternalHost
    target = ExternalHostTarget()
    mothers = (FailedDisableHost, ExternalHostStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "externalHostStateError",
        "event": "failed disable external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable external host error",
        "classDescription": "class contained all basic information/functinality of a failed disable external host error"
    }
