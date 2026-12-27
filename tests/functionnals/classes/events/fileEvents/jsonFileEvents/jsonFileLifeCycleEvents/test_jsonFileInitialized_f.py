"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileInitialized
    target = JsonFileTarget()
