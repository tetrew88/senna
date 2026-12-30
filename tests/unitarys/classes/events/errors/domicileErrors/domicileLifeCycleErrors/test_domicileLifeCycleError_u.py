"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.domicileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileLifeCycleError
    target = DomicileTarget()
    mothers = (ClassLifeCycleError, DomicileError)
    defaultValues = {
        "eventType": "domicileLifeCycleError",
        "event": "domicile life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile life cycle error",
        "classDescription": "class contained all basic information/functinality of all domicile life cycle error of the core"
    }