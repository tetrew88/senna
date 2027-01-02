"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStorageEvents.backupRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupRegistered
    target = BackupTarget()
    mothers = (BackupStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "backupStorageEvent",
        "event": "backup registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup registered event",
        "classDescription": "class contained all basic information/functinality of a backup registered event"
    }
