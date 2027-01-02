"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupConformityChecked
    target = BackupTarget()
