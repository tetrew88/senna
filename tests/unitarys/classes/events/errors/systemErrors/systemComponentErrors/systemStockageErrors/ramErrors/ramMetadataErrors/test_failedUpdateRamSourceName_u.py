"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRamSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRamSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRamSourceName
    target = RamTarget()
    mothers = (FailedUpdateSystemStockageSourceName, RamMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "ramMetadataError",
        "event": "failed update ram source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update ram source name error",
        "classDescription": "class contained all basic information/functinality of a failed update ram source name error"
    }
