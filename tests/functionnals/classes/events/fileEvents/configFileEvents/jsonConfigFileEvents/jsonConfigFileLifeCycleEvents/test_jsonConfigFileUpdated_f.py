"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileUpdated
    target = JsonConfigFileTarget()
