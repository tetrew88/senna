"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileExpired
    target = JsonFileTarget()
