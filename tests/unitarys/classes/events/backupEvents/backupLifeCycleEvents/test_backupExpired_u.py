"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupExpired
    target = BackupTarget()
    mothers = (BackupLifeCycleEvent,)
    defaultValues = {
        "eventType": "backupLifeCycleEvent",
        "event": "backup expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup expired event",
        "classDescription": "class contained all basic information/functinality of a backup expired event"
    }
