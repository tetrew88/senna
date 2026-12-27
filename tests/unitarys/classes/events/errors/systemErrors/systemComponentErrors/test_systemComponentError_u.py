"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentError
    target = SystemComponentTarget()
    mothers = (SystemComponentEvent, ClassError)
    defaultValues = {
        "eventType": "systemComponentError",
        "event": "system component error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component error",
        "classDescription": "class contained all basic information/functinality of all system component error of the core"
    }
