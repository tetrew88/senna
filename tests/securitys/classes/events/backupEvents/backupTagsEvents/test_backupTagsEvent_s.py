"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupTagsEvents.backupTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupTagsEvent
    target = BackupTarget()
