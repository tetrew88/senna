"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileLockedError
    target = ConfigFileTarget()
