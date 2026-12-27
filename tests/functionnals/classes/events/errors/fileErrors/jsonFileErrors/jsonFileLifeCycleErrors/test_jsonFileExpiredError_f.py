"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.jsonFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileExpiredError
    target = JsonFileTarget()
