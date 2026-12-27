"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileLockedError
    target = JsonFileTarget()
