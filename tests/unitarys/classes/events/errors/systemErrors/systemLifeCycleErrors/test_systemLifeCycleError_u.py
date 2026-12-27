"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemLifeCycleErrors.systemLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemLifeCycleError
    target = SystemTarget()
    mothers = (ClassLifeCycleError, SystemError)
    defaultValues = {
        "eventType": "systemLifeCycleError",
        "event": "system life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system life cycle error",
        "classDescription": "class contained all basic information/functinality of all system life cycle error of the core"
    }
