"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileAccessEvents.configFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileAccessEvent
    target = ConfigFileTarget()
