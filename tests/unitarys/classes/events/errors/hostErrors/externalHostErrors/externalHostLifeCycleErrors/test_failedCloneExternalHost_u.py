"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedCloneExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneExternalHost
    target = ExternalHostTarget()
    mothers = (FailedCloneHost, ExternalHostLifeCycleError)
    defaultValues = {
        "eventType": "externalHostLifeCycleError",
        "event": "failed clone external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone external host error",
        "classDescription": "class contained all basic information/functinality of a failed clone external host error"
    }
