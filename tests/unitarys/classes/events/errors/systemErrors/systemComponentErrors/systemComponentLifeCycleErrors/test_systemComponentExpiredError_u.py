"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.systemComponentExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentExpiredError
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleError,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleError",
        "event": "system component expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of system component expired error",
        "classDescription": "class contained all basic information/functinality of a system component expired error"
    }
