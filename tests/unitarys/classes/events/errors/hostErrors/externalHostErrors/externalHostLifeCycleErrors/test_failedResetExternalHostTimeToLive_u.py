"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedResetExternalHostTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetExternalHostTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetExternalHostTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetExternalHostTimeToLive
    target = ExternalHostTarget()
    mothers = (FailedResetHostTimeToLive, ExternalHostLifeCycleError)
    defaultValues = {
        "eventType": "externalHostLifeCycleError",
        "event": "failed reset external host time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset external host time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset external host time to live error"
    }
