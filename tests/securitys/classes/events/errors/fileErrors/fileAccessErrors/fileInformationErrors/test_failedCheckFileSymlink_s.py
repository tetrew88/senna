"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFileSymlink
    target = FileTarget()
