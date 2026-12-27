"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileLockedError
    target = ConfigFileTarget()
