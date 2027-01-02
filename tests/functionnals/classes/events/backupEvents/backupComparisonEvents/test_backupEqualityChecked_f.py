"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupComparisonEvents.backupEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupEqualityChecked
    target = BackupTarget()
