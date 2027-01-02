"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupStateEvents.backupActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupActivated
    target = BackupTarget()
