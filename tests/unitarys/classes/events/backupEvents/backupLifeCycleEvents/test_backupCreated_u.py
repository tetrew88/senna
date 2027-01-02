"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupCreated
    target = BackupTarget()
    mothers = (BackupLifeCycleEvent,)
    defaultValues = {
        "eventType": "backupLifeCycleEvent",
        "event": "backup created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup created event",
        "classDescription": "class contained all basic information/functinality of a backup created event"
    }
