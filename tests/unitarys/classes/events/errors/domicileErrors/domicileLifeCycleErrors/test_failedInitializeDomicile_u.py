"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedInitializeDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeDomicile
    target = DomicileTarget()
    mothers = (DomicileLifeCycleError,)
    defaultValues = {
        "eventType": "domicileLifeCycleError",
        "event": "failed initialize domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize domicile error",
        "classDescription": "class contained all basic information/functinality of a failed initialize domicile error"
    }