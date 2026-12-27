"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileChecksumVerified
    target = JsonConfigFileTarget()
