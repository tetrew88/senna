"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileExtraDataUpdated
    target = ConfigFileTarget()
