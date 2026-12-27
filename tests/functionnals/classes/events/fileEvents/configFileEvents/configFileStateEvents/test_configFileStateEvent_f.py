"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileStateEvent
    target = ConfigFileTarget()
