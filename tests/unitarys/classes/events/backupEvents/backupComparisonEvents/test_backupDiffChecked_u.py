"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupComparisonEvents.backupDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_backupDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the BackupDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = BackupDiffChecked
    target = BackupTarget()
    mothers = (BackupComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "backupComparisonEvent",
        "event": "backup diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup diff checked event",
        "classDescription": "class contained all basic information/functinality of a backup diff checked event"
    }
