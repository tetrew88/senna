"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileModificationDenied
    target = ConfigFileTarget()
