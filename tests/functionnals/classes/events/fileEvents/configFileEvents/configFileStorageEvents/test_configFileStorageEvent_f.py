"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileStorageEvent
    target = ConfigFileTarget()
