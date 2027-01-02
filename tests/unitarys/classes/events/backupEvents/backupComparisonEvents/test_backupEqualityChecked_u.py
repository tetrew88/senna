"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupComparisonEvents.backupEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_backupEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the BackupEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = BackupEqualityChecked
    target = BackupTarget()
    mothers = (BackupComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "backupComparisonEvent",
        "event": "backup equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup equality checked event",
        "classDescription": "class contained all basic information/functinality of a backup equality checked event"
    }
