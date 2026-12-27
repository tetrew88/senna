"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileIdentityUpdated
    target = ConfigFileTarget()
