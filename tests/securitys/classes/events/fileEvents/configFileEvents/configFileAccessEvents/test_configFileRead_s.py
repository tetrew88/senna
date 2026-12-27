"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileRead
    target = ConfigFileTarget()
