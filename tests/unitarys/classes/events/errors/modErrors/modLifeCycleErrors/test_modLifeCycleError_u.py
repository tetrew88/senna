"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.modLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModLifeCycleError
    target = ModTarget()
    mothers = (ClassLifeCycleError, ModError)
    defaultValues = {
        "eventType": "modLifeCycleError",
        "event": "mod life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod life cycle error",
        "classDescription": "class contained all basic information/functinality of all mod life cycle error of the core"
    }
