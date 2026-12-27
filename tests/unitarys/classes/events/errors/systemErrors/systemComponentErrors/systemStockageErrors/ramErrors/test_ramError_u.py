"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamError
    target = RamTarget()
    mothers = (RamEvent, SystemStockageError)
    defaultValues = {
        "eventType": "ramError",
        "event": "ram error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram error",
        "classDescription": "class contained all basic information/functinality of all ram error of the core"
    }
