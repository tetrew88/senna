"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileInitialized
    target = JsonFileTarget()
