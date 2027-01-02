"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupUpdated
    target = BackupTarget()
    mothers = (BackupLifeCycleEvent,)
    defaultValues = {
        "eventType": "backupLifeCycleEvent",
        "event": "backup updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup updated event",
        "classDescription": "class contained all basic information/functinality of a backup updated event"
    }
