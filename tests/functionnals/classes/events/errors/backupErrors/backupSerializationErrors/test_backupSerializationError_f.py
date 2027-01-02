"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupSerializationErrors.backupSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupSerializationError
    target = BackupTarget()
