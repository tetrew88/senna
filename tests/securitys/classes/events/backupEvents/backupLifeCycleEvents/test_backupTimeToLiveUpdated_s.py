"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupTimeToLiveUpdated
    target = BackupTarget()
