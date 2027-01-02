"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupCreated
    target = BackupTarget()
