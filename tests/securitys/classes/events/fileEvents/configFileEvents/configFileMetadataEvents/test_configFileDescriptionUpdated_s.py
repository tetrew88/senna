"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileDescriptionUpdated
    target = ConfigFileTarget()
