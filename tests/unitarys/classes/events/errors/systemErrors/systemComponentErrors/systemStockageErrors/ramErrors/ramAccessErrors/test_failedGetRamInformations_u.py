"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedGetRamInformations import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedGetRamInformations_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedGetRamInformations

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedGetRamInformations
    target = RamTarget()
    mothers = (FailedGetSystemStockageInformations, RamAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "ramAccessError",
        "event": "failed get ram informations",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed get ram informations error",
        "classDescription": "class contained all basic information/functinality of a failed get ram informations error"
    }
