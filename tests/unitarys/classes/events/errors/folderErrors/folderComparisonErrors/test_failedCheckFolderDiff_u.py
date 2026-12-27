"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.failedCheckFolderDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckFolderDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFolderDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckFolderDiff
    target = FolderTarget()
    mothers = (FolderComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "folderComparisonError",
        "event": "failed check folder diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check folder diff error",
        "classDescription": "class contained all basic information/functinality of a failed check folder diff error"
    }
