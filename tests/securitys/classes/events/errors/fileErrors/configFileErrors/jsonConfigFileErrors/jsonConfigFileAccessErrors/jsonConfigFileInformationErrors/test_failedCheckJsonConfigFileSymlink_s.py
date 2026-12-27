"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedCheckJsonConfigFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonConfigFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonConfigFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonConfigFileSymlink
    target = JsonConfigFileTarget()
