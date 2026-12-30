"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicilePriorityError
    target = DomicileTarget()
    mothers = (DomicileStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "domicileStateError",
        "event": "domicile priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of domicile priority error",
        "classDescription": "class contained all basic information/functinality of a domicile priority error"
    }