"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileInactiveError
    target = JsonFileTarget()
