"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupMetadataEvents.backupMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupMetadataEvent
    target = BackupTarget()
    mothers = (ClassMetadataEvent, BackupEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "backupMetadataEvent",
        "event": "backup metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup metadata event",
        "classDescription": "class contained all basic information/functinality of a backup metadata event"
    }
