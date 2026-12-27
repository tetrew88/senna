"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileCreated
    target = ConfigFileTarget()
