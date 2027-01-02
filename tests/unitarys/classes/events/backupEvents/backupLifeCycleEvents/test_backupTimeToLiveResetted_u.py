"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupTimeToLiveResetted
    target = BackupTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (BackupTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "backupLifeCycleEvent",
        "event": "backup time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a backup time to live resetted event"
    }
