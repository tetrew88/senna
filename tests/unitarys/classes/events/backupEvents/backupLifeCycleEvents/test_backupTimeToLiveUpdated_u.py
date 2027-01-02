"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupTimeToLiveUpdated
    target = BackupTarget()
    mothers = (BackupLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "backupLifeCycleEvent",
        "event": "backup time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup time to live updated event",
        "classDescription": "class contained all basic information/functinality of a backup time to live updated event"
    }
