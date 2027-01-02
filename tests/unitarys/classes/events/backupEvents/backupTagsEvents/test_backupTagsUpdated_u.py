"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupTagsEvents.backupTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupTagsUpdated
    target = BackupTarget()
    mothers = (BackupTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "backupTagsEvent",
        "event": "backup tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup tags updated event",
        "classDescription": "class contained all basic information/functinality of a backup tags updated event"
    }
