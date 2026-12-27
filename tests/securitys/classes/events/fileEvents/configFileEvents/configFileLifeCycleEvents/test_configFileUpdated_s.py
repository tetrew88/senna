"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileLifeCycleEvents.configFileUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileUpdated
    target = ConfigFileTarget()
