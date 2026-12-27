"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileEvent
    target = ConfigFileTarget()
