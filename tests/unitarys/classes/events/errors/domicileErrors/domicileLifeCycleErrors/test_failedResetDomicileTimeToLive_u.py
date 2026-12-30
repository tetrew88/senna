"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedResetDomicileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetDomicileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetDomicileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetDomicileTimeToLive
    target = DomicileTarget()
    mothers = (DomicileLifeCycleError,)
    defaultValues = {
        "eventType": "domicileLifeCycleError",
        "event": "failed reset domicile time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset domicile time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset domicile time to live error"
    }