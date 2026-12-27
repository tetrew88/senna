"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.failedUpdateRamExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRamExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRamExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRamExtraData
    target = RamTarget()
    mothers = (FailedUpdateSystemStockageExtraData, RamMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "ramMetadataError",
        "event": "failed update ram extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update ram extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update ram extra data error"
    }
