"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupTimeToLiveResetted
    target = BackupTarget()
