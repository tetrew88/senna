"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupTagsEvents.backupTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupTagsUpdated
    target = BackupTarget()
