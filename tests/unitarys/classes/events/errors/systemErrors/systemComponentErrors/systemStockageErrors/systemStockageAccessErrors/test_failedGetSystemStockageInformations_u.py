"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageAccessErrors.failedGetSystemStockageInformations import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetSystemStockageInformations_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetSystemStockageInformations

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetSystemStockageInformations
    target = SystemStockageTarget()
    mothers = (FailedGetSystemComponentInformations, SystemStockageAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "systemStockageAccessError",
        "event": "failed get system stockage informations",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get system stockage informations error",
        "classDescription": "class contained all basic information/functinality of a failed get system stockage informations error"
    }
