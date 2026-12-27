"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileModificationDenied
    target = JsonConfigFileTarget()
