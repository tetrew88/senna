"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedInspectRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectRam
    target = RamTarget()
    mothers = (FailedInspectSystemStockage, RamAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "ramAccessError",
        "event": "failed inspect ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect ram error",
        "classDescription": "class contained all basic information/functinality of a failed inspect ram error"
    }
