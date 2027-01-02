"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupTagsEvents.backupTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupTagRemoved
    target = BackupTarget()
