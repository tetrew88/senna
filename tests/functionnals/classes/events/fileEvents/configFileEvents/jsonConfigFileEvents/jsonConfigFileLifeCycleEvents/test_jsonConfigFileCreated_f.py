"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileCreated
    target = JsonConfigFileTarget()
