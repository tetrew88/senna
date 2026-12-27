"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileSourceNameUpdated
    target = ConfigFileTarget()
