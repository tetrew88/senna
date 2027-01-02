"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupDisabled
    target = BackupTarget()
