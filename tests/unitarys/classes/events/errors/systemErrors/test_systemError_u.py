"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemError
    target = SystemTarget()
    mothers = (SystemEvent, ClassError)
    defaultValues = {
        "eventType": "systemError",
        "event": "system error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system error",
        "classDescription": "class contained all basic information/functinality of all system error of the core"
    }
