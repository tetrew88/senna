"""extra import"""
import unittest

"""core imports"""
from classes.events.backupEvents.backupAccessEvents.backupAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupAccessEvent
    target = BackupTarget()
