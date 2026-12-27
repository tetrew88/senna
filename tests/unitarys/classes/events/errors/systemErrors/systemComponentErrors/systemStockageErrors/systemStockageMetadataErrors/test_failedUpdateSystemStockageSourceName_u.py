"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemStockageSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemStockageSourceName
    target = SystemStockageTarget()
    mothers = (FailedUpdateSystemComponentSourceName, FailedUpdateFolderSourceName, SystemStockageMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "systemStockageMetadataError",
        "event": "failed update system stockage source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system stockage source name error",
        "classDescription": "class contained all basic information/functinality of a failed update system stockage source name error"
    }
