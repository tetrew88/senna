"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupSerializationEvents.backupDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_backupDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BackupDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BackupDeserialized
    target = BackupTarget()
