"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileExpired
    target = JsonFileTarget()
