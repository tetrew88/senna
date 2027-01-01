"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusError
    target = BusTarget()
    mothers = (BusEvent, ClassError)
    defaultValues = {
        "eventType": "busError",
        "event": "bus error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus error",
        "classDescription": "class contained all basic information/functinality of all bus error of the core"
    }
