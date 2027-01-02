"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupCloned
    target = BackupTarget()
