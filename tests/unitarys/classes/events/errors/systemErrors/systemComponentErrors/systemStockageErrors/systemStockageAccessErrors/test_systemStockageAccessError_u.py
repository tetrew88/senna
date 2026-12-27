"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageAccessError
    target = SystemStockageTarget()
    mothers = (SystemComponentAccessError, FolderAccessError, SystemStockageError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemStockageAccessError",
        "event": "system stockage access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system stockage access error",
        "classDescription": "class contained all basic information/functinality of a system stockage access error"
    }
