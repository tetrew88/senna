"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileChecksumVerified
    target = ConfigFileTarget()
