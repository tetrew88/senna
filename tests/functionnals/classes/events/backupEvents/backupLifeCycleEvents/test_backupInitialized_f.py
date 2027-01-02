"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupInitialized
    target = BackupTarget()
