"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.jsonFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileExpiredError
    target = JsonFileTarget()
