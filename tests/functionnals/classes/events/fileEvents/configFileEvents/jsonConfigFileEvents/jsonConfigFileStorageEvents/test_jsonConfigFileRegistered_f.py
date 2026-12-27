"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileRegistered
    target = JsonConfigFileTarget()
