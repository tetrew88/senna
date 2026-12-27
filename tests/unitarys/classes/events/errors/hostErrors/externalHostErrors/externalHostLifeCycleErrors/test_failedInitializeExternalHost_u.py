"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedInitializeExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeExternalHost
    target = ExternalHostTarget()
    mothers = (FailedInitializeHost, ExternalHostLifeCycleError)
    defaultValues = {
        "eventType": "externalHostLifeCycleError",
        "event": "failed initialize external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize external host error",
        "classDescription": "class contained all basic information/functinality of a failed initialize external host error"
    }
