"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupPriorityChanged
    target = BackupTarget()
