"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileDescriptionUpdated
    target = ConfigFileTarget()
