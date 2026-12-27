"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileAccessError
    target = JsonFileTarget()
