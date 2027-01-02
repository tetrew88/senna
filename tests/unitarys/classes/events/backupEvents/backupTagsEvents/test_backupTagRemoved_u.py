"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupTagsEvents.backupTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupTagRemoved
    target = BackupTarget()
    mothers = (BackupTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "backupTagsEvent",
        "event": "backup tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup tag removed event",
        "classDescription": "class contained all basic information/functinality of a backup tag removed event"
    }
