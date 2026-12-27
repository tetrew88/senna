"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedUpdateExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalHost
    target = ExternalHostTarget()
    mothers = (FailedUpdateHost, ExternalHostLifeCycleError)
    defaultValues = {
        "eventType": "externalHostLifeCycleError",
        "event": "failed update external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external host error",
        "classDescription": "class contained all basic information/functinality of a failed update external host error"
    }
