"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFilePathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFilePathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFilePathUpdated
    target = ConfigFileTarget()
