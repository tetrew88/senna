"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentStateErrors.systemComponentStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentStateError
    target = SystemComponentTarget()
    mothers = (ClassStateError, SystemComponentError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemComponentStateError",
        "event": "system component state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component state error",
        "classDescription": "class contained all basic information/functinality of all system component state error of the core"
    }
