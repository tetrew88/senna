"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileExtraDataUpdated
    target = ConfigFileTarget()
