"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupTimeToLiveResetted
    target = BackupTarget()
