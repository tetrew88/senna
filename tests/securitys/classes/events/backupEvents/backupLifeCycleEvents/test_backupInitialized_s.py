"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupInitialized
    target = BackupTarget()
