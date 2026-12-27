"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileTagsUpdated
    target = ConfigFileTarget()
