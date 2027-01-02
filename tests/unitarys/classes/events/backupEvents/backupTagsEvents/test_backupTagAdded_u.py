"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupTagsEvents.backupTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_backupTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BackupTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BackupTagAdded
    target = BackupTarget()
    mothers = (BackupTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "backupTagsEvent",
        "event": "backup tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of backup tag added event",
        "classDescription": "class contained all basic information/functinality of a backup tag added event"
    }
