"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileStateEvent
    target = ConfigFileTarget()
