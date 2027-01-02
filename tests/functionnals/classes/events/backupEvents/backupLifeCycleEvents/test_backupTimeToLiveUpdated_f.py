"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupTimeToLiveUpdated
    target = BackupTarget()
