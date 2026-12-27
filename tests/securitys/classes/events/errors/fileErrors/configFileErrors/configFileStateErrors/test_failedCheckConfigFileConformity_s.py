"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedCheckConfigFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckConfigFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckConfigFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckConfigFileConformity
    target = ConfigFileTarget()
