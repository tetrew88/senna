"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileAttributeNotConform
    target = ConfigFileTarget()
