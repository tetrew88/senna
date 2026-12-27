"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileChecksumVerified
    target = ConfigFileTarget()
