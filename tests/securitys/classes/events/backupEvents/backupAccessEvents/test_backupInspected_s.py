"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupAccessEvents.backupInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupInspected
    target = BackupTarget()
