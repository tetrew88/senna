"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedActivateDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateDomicile
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "domicileStateError",
        "event": "failed activate domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate domicile error",
        "classDescription": "class contained all basic information/functinality of a failed activate domicile error"
    }