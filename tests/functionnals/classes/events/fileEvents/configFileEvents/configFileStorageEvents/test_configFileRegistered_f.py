"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileRegistered
    target = ConfigFileTarget()
