"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileChecksumVerified
    target = JsonFileTarget()
