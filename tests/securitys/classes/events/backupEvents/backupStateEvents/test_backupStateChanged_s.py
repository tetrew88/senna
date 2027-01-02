"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupStateChanged
    target = BackupTarget()
