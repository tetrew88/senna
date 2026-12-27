"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedCreateExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateExternalHost
    target = ExternalHostTarget()
    mothers = (FailedCreateHost, ExternalHostLifeCycleError)
    defaultValues = {
        "eventType": "externalHostLifeCycleError",
        "event": "failed create external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create external host error",
        "classDescription": "class contained all basic information/functinality of a failed create external host error"
    }
