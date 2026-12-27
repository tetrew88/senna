"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedActivateExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateExternalHost
    target = ExternalHostTarget()
    mothers = (FailedActivateHost, ExternalHostStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "externalHostStateError",
        "event": "failed activate external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate external host error",
        "classDescription": "class contained all basic information/functinality of a failed activate external host error"
    }
