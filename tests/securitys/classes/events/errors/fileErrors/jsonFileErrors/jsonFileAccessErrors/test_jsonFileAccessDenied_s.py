"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileAccessDenied
    target = JsonFileTarget()
