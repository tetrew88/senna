"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileNotConform
    target = JsonConfigFileTarget()
