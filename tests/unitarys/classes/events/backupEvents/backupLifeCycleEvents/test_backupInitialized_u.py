"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupInitialized
    target = BackupTarget()
    mothers = (BackupLifeCycleEvent,)
    defaultValues = {
        "eventType": "backupLifeCycleEvent",
        "event": "backup initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup initialized event",
        "classDescription": "class contained all basic information/functinality of a backup initialized event"
    }
