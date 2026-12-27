"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.ramAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamAccessDenied
    target = RamTarget()
    mothers = (SystemStockageAccessDenied, RamAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "ramAccessError",
        "event": "ram access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of ram access denied error",
        "classDescription": "class contained all basic information/functinality of a ram access denied error"
    }
