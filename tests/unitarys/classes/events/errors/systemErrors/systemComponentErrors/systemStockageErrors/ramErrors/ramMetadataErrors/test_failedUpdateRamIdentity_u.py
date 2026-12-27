"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRamIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRamIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRamIdentity
    target = RamTarget()
    mothers = (FailedUpdateSystemStockageIdentity, RamMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "ramMetadataError",
        "event": "failed update ram identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update ram identity error",
        "classDescription": "class contained all basic information/functinality of a failed update ram identity error"
    }
