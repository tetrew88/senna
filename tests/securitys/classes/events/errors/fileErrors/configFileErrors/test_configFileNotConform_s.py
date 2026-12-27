"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileNotConform
    target = ConfigFileTarget()
