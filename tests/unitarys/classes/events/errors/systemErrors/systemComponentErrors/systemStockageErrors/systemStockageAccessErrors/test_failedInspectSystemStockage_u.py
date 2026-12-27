"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedInspectSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedInspectSystemComponent, FailedInspectFolder, SystemStockageAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "systemStockageAccessError",
        "event": "failed inspect system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed inspect system stockage error"
    }
