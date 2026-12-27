"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileModificationDenied
    target = JsonConfigFileTarget()
