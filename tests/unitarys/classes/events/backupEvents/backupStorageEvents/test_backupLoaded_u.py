"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupLoaded
    target = BackupTarget()
    mothers = (BackupStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "backupStorageEvent",
        "event": "backup loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup loaded event",
        "classDescription": "class contained all basic information/functinality of a backup loaded event"
    }
