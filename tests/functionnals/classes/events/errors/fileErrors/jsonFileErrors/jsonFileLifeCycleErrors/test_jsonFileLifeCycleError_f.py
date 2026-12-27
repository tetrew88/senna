"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.jsonFileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileLifeCycleError
    target = JsonFileTarget()
