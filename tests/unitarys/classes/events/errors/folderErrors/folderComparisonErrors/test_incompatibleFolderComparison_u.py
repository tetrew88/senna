"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.incompatibleFolderComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleFolderComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleFolderComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleFolderComparison
    target = FolderTarget()
    mothers = (FolderComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "folderComparisonError",
        "event": "incompatible folder comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible folder comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible folder comparison error"
    }
