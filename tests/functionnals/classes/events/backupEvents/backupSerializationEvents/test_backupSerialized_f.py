"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupSerializationEvents.backupSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupSerialized
    target = BackupTarget()
