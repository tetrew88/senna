"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedCreateDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateDomicile
    target = DomicileTarget()
    mothers = (DomicileLifeCycleError,)
    defaultValues = {
        "eventType": "domicileLifeCycleError",
        "event": "failed create domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create domicile error",
        "classDescription": "class contained all basic information/functinality of a failed create domicile error"
    }