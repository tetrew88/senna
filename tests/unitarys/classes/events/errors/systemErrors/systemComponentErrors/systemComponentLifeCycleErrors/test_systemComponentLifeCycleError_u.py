"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.systemComponentLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentLifeCycleError
    target = SystemComponentTarget()
    mothers = (ClassLifeCycleError, SystemComponentError)
    defaultValues = {
        "eventType": "systemComponentLifeCycleError",
        "event": "system component life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system component life cycle error",
        "classDescription": "class contained all basic information/functinality of all system component life cycle error of the core"
    }
