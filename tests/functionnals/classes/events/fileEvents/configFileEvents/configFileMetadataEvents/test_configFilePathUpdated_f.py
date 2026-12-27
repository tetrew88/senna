"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFilePathUpdated
    target = ConfigFileTarget()
