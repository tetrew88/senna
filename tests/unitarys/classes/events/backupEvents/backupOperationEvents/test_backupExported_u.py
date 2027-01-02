"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupOperationEvents.backupExported import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupExported_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupExported

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupExported
    target = BackupTarget()
    mothers = (BackupOperationEvent,)
    defaultValues = {
        "backupAction": "export",
        "eventType": "backupOperationEvent",
        "event": "backup exported",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup exported event",
        "classDescription": "class contained all basic information/functinality of a backup exported event"
    }
