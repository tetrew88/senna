"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileUnregistered
    target = ConfigFileTarget()
