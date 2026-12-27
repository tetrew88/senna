"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileSerializationEvents.configFileSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileSerializationEvent
    target = ConfigFileTarget()
