"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupUpdated
    target = BackupTarget()
