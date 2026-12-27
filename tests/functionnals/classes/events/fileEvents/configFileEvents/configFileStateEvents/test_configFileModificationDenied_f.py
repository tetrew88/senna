"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileStateEvents.configFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileModificationDenied
    target = ConfigFileTarget()
