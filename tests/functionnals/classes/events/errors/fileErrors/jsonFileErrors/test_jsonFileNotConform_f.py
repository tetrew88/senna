"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileNotConform
    target = JsonFileTarget()
