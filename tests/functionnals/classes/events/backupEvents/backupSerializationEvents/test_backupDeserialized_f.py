"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupSerializationEvents.backupDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupDeserialized
    target = BackupTarget()
