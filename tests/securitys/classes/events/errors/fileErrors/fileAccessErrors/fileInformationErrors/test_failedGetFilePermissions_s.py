"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedGetFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetFilePermissions
    target = FileTarget()
