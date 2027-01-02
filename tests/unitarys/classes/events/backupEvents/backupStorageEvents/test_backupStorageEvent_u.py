"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupStorageEvent
    target = BackupTarget()
    mothers = (ClassStorageEvent, BackupEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "backupStorageEvent",
        "event": "backup storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup storage event",
        "classDescription": "class contained all basic information/functinality of a backup storage event"
    }
