"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupComparisonErrors.backupComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_backupComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the BackupComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = BackupComparisonError
    target = BackupTarget()
    mothers = (ClassComparisonError, BackupError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "backupComparisonError",
        "event": "backup comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of backup comparison error",
        "classDescription": "class contained all basic information/functinality of all backup comparison error of the core"
    }
