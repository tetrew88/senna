"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileNotConform
    target = JsonConfigFileTarget()
