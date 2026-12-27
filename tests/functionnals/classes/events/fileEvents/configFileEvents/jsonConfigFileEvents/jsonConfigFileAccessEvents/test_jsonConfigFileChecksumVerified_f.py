"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileChecksumVerified
    target = JsonConfigFileTarget()
