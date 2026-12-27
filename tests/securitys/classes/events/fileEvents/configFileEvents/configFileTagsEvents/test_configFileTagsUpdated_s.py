"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileTagsEvents.configFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileTagsUpdated
    target = ConfigFileTarget()
