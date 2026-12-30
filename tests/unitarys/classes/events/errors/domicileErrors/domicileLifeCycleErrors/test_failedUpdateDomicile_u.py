"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedUpdateDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicile
    target = DomicileTarget()
    mothers = (DomicileLifeCycleError,)
    defaultValues = {
        "eventType": "domicileLifeCycleError",
        "event": "failed update domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile error"
    }