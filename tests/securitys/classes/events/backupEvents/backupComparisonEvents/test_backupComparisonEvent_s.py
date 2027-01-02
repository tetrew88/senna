"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupComparisonEvents.backupComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupComparisonEvent
    target = BackupTarget()
