"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedUnlockDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockDomicile
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileStateError",
        "event": "failed unlock domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock domicile error",
        "classDescription": "class contained all basic information/functinality of a failed unlock domicile error"
    }