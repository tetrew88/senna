"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedCheckConfigFileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckConfigFileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckConfigFileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckConfigFileConformity
    target = ConfigFileTarget()
