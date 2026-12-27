"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileAccessDenied
    target = ConfigFileTarget()
