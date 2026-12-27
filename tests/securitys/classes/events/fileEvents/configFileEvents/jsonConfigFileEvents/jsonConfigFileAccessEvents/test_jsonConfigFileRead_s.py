"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileRead
    target = JsonConfigFileTarget()
