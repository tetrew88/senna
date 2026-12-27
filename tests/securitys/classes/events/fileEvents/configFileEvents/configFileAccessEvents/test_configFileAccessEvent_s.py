"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileAccessEvent
    target = ConfigFileTarget()
