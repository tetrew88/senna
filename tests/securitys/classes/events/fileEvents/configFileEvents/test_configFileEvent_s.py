"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileEvent
    target = ConfigFileTarget()
