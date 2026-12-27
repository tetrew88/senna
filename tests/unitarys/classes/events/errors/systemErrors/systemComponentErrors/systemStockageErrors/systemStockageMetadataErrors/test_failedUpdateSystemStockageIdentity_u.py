"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemStockageIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemStockageIdentity
    target = SystemStockageTarget()
    mothers = (FailedUpdateSystemComponentIdentity, FailedUpdateFolderIdentity, SystemStockageMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "systemStockageMetadataError",
        "event": "failed update system stockage identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system stockage identity error",
        "classDescription": "class contained all basic information/functinality of a failed update system stockage identity error"
    }
