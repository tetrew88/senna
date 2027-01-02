"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupUpdated
    target = BackupTarget()
