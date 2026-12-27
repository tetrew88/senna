"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.systemStockageMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageMetadataError
    target = SystemStockageTarget()
    mothers = (SystemComponentMetadataError, FolderMetadataError, SystemStockageError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "systemStockageMetadataError",
        "event": "system stockage metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system stockage metadata error",
        "classDescription": "class contained all basic information/functinality of a system stockage metadata error"
    }
