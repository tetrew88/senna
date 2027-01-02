"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupEvent
    target = BackupTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "backupEvent",
        "event": "backup event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup event",
        "classDescription": "class contained all basic information/functinality of all backup event of the core"
    }
