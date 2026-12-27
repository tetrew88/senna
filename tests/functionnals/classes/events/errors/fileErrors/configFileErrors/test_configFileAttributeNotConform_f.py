"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileAttributeNotConform
    target = ConfigFileTarget()
