"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.configFileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileReadOnlyError
    target = ConfigFileTarget()
