"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.jsonFileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileLifeCycleError
    target = JsonFileTarget()
