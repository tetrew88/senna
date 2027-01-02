"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupComparisonErrors.incompatibleBackupComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleBackupComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleBackupComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleBackupComparison
    target = BackupTarget()
    mothers = (BackupComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "backupComparisonError",
        "event": "incompatible backup comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible backup comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible backup comparison error"
    }
