"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileAccessDenied
    target = JsonFileTarget()
