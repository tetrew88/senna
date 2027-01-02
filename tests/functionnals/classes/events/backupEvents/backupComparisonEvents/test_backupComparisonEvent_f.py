"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupComparisonEvents.backupComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupComparisonEvent
    target = BackupTarget()
