"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileNotConform
    target = JsonFileTarget()
