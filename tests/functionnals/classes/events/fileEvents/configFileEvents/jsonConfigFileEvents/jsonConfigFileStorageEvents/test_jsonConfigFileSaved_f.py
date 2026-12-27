"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileSaved
    target = JsonConfigFileTarget()
