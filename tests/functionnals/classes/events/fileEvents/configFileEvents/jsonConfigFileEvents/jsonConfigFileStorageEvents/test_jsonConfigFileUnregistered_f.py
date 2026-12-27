"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileUnregistered
    target = JsonConfigFileTarget()
