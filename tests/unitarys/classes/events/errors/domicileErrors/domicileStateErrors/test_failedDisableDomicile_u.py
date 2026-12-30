"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedDisableDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableDomicile
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "domicileStateError",
        "event": "failed disable domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable domicile error",
        "classDescription": "class contained all basic information/functinality of a failed disable domicile error"
    }