"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupComparisonEvents.backupEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupEqualityChecked
    target = BackupTarget()
