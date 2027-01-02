"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupOperationEvents.backupRestored import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupRestored_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupRestored

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupRestored
    target = BackupTarget()
    mothers = (BackupOperationEvent,)
    defaultValues = {
        "backupAction": "restore",
        "eventType": "backupOperationEvent",
        "event": "backup restored",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup restored event",
        "classDescription": "class contained all basic information/functinality of a backup restored event"
    }
