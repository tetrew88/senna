"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedCloneDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneDomicile
    target = DomicileTarget()
    mothers = (DomicileLifeCycleError,)
    defaultValues = {
        "eventType": "domicileLifeCycleError",
        "event": "failed clone domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone domicile error",
        "classDescription": "class contained all basic information/functinality of a failed clone domicile error"
    }