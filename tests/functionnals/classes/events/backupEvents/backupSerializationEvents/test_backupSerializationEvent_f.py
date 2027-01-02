"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupSerializationEvents.backupSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupSerializationEvent
    target = BackupTarget()
