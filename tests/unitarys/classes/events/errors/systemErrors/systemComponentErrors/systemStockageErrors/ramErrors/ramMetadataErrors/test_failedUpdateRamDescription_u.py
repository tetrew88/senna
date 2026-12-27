"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRamDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRamDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRamDescription
    target = RamTarget()
    mothers = (FailedUpdateSystemStockageDescription, RamMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "ramMetadataError",
        "event": "failed update ram description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update ram description error",
        "classDescription": "class contained all basic information/functinality of a failed update ram description error"
    }
