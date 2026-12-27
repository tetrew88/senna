"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileError
    target = ConfigFileTarget()
