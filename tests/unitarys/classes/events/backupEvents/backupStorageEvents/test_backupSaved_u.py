"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupSaved
    target = BackupTarget()
    mothers = (BackupStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "backupStorageEvent",
        "event": "backup saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup saved event",
        "classDescription": "class contained all basic information/functinality of a backup saved event"
    }
