"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStorageEvents.configFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileLoaded
    target = ConfigFileTarget()
