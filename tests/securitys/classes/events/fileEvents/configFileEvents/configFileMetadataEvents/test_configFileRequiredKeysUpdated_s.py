"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileRequiredKeysUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileRequiredKeysUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileRequiredKeysUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileRequiredKeysUpdated
    target = ConfigFileTarget()
