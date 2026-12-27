"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileChecksumComputed
    target = ConfigFileTarget()
