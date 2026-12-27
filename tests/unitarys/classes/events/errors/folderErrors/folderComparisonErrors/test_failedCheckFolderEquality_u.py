"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderComparisonErrors.failedCheckFolderEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckFolderEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckFolderEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckFolderEquality
    target = FolderTarget()
    mothers = (FolderComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "folderComparisonError",
        "event": "failed check folder equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check folder equality error",
        "classDescription": "class contained all basic information/functinality of a failed check folder equality error"
    }
