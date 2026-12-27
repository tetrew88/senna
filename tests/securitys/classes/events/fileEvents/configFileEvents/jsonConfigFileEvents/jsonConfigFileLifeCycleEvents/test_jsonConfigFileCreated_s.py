"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileCreated
    target = JsonConfigFileTarget()
