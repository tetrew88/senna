"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupOperationEvents.backupImported import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupImported_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupImported

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupImported
    target = BackupTarget()
    mothers = (BackupOperationEvent,)
    defaultValues = {
        "backupAction": "import",
        "eventType": "backupOperationEvent",
        "event": "backup imported",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup imported event",
        "classDescription": "class contained all basic information/functinality of a backup imported event"
    }
