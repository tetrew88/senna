"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileNotConform
    target = ConfigFileTarget()
