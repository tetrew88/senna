"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramMetadataErrors.ramMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamMetadataError
    target = RamTarget()
    mothers = (SystemStockageMetadataError, RamError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "ramMetadataError",
        "event": "ram metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of ram metadata error",
        "classDescription": "class contained all basic information/functinality of a ram metadata error"
    }
