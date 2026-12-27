"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedCheckConfigFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckConfigFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckConfigFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckConfigFileSymlink
    target = ConfigFileTarget()
