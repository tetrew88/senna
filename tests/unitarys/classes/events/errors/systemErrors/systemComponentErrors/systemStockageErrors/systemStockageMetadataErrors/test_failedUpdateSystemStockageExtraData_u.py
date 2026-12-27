"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemStockageExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemStockageExtraData
    target = SystemStockageTarget()
    mothers = (FailedUpdateSystemComponentExtraData, FailedUpdateFolderExtraData, SystemStockageMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "systemStockageMetadataError",
        "event": "failed update system stockage extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system stockage extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update system stockage extra data error"
    }
