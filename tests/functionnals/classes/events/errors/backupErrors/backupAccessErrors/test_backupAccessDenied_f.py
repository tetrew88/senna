"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.backupErrors.backupAccessErrors.backupAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_backupAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BackupAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BackupAccessDenied
    target = BackupTarget()
