"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileMetadataEvents.configFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileIdentityUpdated
    target = ConfigFileTarget()
