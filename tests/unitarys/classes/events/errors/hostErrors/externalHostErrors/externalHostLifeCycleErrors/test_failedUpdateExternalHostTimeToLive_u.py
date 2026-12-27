"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedUpdateExternalHostTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateExternalHostTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateExternalHostTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateExternalHostTimeToLive
    target = ExternalHostTarget()
    mothers = (FailedUpdateHostTimeToLive, ExternalHostLifeCycleError)
    defaultValues = {
        "eventType": "externalHostLifeCycleError",
        "event": "failed update external host time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update external host time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update external host time to live error"
    }
