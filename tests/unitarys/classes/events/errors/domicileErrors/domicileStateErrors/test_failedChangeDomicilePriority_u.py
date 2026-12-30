"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedChangeDomicilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeDomicilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeDomicilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeDomicilePriority
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "domicileStateError",
        "event": "failed change domicile priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change domicile priority error",
        "classDescription": "class contained all basic information/functinality of a failed change domicile priority error"
    }