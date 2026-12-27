"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileError
    target = JsonFileTarget()
