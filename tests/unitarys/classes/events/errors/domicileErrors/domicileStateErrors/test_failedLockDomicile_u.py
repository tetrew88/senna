"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedLockDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockDomicile
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileStateError",
        "event": "failed lock domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock domicile error",
        "classDescription": "class contained all basic information/functinality of a failed lock domicile error"
    }