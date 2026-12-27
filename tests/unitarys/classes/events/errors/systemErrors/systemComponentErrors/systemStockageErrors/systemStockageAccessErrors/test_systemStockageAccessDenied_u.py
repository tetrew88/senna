"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.systemStockageAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageAccessDenied
    target = SystemStockageTarget()
    mothers = (SystemComponentAccessDenied, FolderAccessDenied, SystemStockageAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "systemStockageAccessError",
        "event": "system stockage access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of system stockage access denied error",
        "classDescription": "class contained all basic information/functinality of a system stockage access denied error"
    }
