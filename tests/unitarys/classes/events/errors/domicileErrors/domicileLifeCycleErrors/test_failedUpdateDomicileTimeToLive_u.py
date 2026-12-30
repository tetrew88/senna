"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedUpdateDomicileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileTimeToLive
    target = DomicileTarget()
    mothers = (DomicileLifeCycleError,)
    defaultValues = {
        "eventType": "domicileLifeCycleError",
        "event": "failed update domicile time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile time to live error"
    }