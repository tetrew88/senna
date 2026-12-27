"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileChecksumComputed
    target = JsonConfigFileTarget()
