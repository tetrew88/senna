"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.systemStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStateError
    target = SystemTarget()
    mothers = (ClassStateError, SystemError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemStateError",
        "event": "system state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system state error",
        "classDescription": "class contained all basic information/functinality of all system state error of the core"
    }
