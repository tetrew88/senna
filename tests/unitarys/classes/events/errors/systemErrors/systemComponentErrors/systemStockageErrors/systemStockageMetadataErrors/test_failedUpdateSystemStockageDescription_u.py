"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemStockageDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemStockageDescription
    target = SystemStockageTarget()
    mothers = (FailedUpdateSystemComponentDescription, FailedUpdateFolderDescription, SystemStockageMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "systemStockageMetadataError",
        "event": "failed update system stockage description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system stockage description error",
        "classDescription": "class contained all basic information/functinality of a failed update system stockage description error"
    }
