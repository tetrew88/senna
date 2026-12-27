"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.ramAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamAccessError
    target = RamTarget()
    mothers = (SystemStockageAccessError, RamError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "ramAccessError",
        "event": "ram access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of ram access error",
        "classDescription": "class contained all basic information/functinality of a ram access error"
    }
