"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.folderComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_folderComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FolderComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FolderComparisonError
    target = FolderTarget()
    mothers = (ClassComparisonError, FolderError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "folderComparisonError",
        "event": "folder comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of folder comparison error",
        "classDescription": "class contained all basic information/functinality of all folder comparison error of the core"
    }
