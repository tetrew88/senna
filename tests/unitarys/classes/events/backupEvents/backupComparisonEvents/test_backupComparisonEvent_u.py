"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupComparisonEvents.backupComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_backupComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the BackupComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = BackupComparisonEvent
    target = BackupTarget()
    mothers = (ClassComparisonEvent, BackupEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "backupComparisonEvent",
        "event": "backup comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup comparison event",
        "classDescription": "class contained all basic information/functinality of a backup comparison event"
    }
