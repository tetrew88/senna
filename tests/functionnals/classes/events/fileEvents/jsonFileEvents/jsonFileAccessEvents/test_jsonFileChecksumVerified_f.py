"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileChecksumVerified
    target = JsonFileTarget()
