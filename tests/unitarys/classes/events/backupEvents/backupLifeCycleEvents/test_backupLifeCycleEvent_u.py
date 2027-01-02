"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupLifeCycleEvent
    target = BackupTarget()
    mothers = (ClassLifeCycleEvent, BackupEvent)
    defaultValues = {
        "eventType": "backupLifeCycleEvent",
        "event": "backup life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup life cycle event",
        "classDescription": "class contained all basic information/functinality of a backup life cycle event"
    }
