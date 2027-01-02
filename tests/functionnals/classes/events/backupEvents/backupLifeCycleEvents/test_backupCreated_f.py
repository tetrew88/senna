"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupLifeCycleEvents.backupCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupCreated
    target = BackupTarget()
