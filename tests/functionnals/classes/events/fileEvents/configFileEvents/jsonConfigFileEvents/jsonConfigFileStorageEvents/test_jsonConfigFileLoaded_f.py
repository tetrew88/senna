"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileLoaded
    target = JsonConfigFileTarget()
