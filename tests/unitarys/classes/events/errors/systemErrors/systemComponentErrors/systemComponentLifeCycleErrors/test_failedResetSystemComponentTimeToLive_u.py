"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedResetSystemComponentTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetSystemComponentTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetSystemComponentTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetSystemComponentTimeToLive
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleError,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleError",
        "event": "failed reset system component time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset system component time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset system component time to live error"
    }
