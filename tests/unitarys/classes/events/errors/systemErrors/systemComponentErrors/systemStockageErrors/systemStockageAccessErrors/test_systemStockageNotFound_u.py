"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageNotFound
    target = SystemStockageTarget()
    mothers = (SystemStockageAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemStockageAccessError",
        "event": "system stockage not found",
        "eventCode": 404,
        "eventLevel": 3,
        "description": "instance of system stockage not found error",
        "classDescription": "class contained all basic information/functinality of a system stockage not found error"
    }
